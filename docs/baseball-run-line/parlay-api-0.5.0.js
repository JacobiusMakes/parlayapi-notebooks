/**
 * ParlayAPI JavaScript / TypeScript SDK.
 *
 * Zero-dependency fetch-based client for https://parlay-api.com, mirroring
 * the official Python SDK (pip install parlay-api). Works in Node.js 18+
 * (native fetch) and modern browsers.
 *
 * Quickstart (sandbox, no API key needed):
 *
 *   import { ParlayAPI } from "parlay-api";
 *
 *   const client = new ParlayAPI({ sandbox: true });
 *   const sports = await client.sports();
 *   const odds = await client.odds("basketball_nba", {
 *     regions: "us",
 *     markets: ["h2h", "spreads", "totals"],
 *   });
 *
 * With a key (free tier: 1,000 credits/month, no card):
 *
 *   const client = new ParlayAPI({ apiKey: "YOUR_KEY" });
 *   const props = await client.props("baseball_mlb", {
 *     markets: ["player_strikeouts", "player_total_bases"],
 *     bookmakers: ["draftkings", "pinnacle", "fanduel"],
 *   });
 *
 * Migrating from the-odds-api: pass `toaCompat: true` and the client calls
 * the /v4 the-odds-api compatible paths (identical paths and response
 * shapes). The default /v1 paths return the same shapes.
 */
export const VERSION = "0.5.0";
const DEFAULT_BASE_URL = "https://parlay-api.com";
const DEFAULT_TIMEOUT_MS = 30000;
const DEFAULT_USER_AGENT = `parlay-api-js/${VERSION}`;
/* ------------------------------------------------------------------ */
/* Errors                                                             */
/* ------------------------------------------------------------------ */
/** Base error for all SDK failures. */
export class ParlayAPIError extends Error {
    constructor(message, status) {
        super(message);
        this.name = "ParlayAPIError";
        this.status = status;
    }
}
/** The API key is missing, malformed, or revoked (HTTP 401). */
export class InvalidAPIKeyError extends ParlayAPIError {
    constructor(message) {
        super(message, 401);
        this.name = "InvalidAPIKeyError";
    }
}
/** The account hit its monthly credit cap (HTTP 403). */
export class CreditLimitExceededError extends ParlayAPIError {
    constructor(message) {
        super(message, 403);
        this.name = "CreditLimitExceededError";
    }
}
/** The per-second rate limit fired (HTTP 429). */
export class RateLimitedError extends ParlayAPIError {
    constructor(message) {
        super(message, 429);
        this.name = "RateLimitedError";
    }
}
/** The requested feature requires a higher tier (HTTP 403). */
export class TierGatedError extends ParlayAPIError {
    constructor(message) {
        super(message, 403);
        this.name = "TierGatedError";
    }
}
/* ------------------------------------------------------------------ */
/* Math helpers (no network)                                          */
/* ------------------------------------------------------------------ */
/** Convert American odds to implied probability. */
export function americanToImplied(american) {
    if (american > 0)
        return 100 / (american + 100);
    return -american / (-american + 100);
}
/**
 * Fractional overround across all outcomes of one market from one bookmaker.
 * Prices must refer to the same event, line and observation time.
 */
export function marketHold(prices) {
    if (!Array.isArray(prices) || prices.length < 2) {
        throw new ParlayAPIError("Include at least two prices for one complete market.");
    }
    let total = 0;
    for (const price of prices) {
        if (!Number.isFinite(price) || Math.abs(price) < 100) {
            throw new ParlayAPIError("American prices must be finite and at most -100 or at least +100.");
        }
        total += americanToImplied(price);
    }
    return total - 1;
}
/** Convert American odds to decimal odds. */
export function americanToDecimal(american) {
    if (american === 0)
        return 1;
    if (american > 0)
        return american / 100 + 1;
    return 100 / -american + 1;
}
/** Convert decimal odds to American odds (rounded to int). */
export function decimalToAmerican(decimal) {
    if (decimal <= 1)
        return 0;
    if (decimal >= 2)
        return Math.round((decimal - 1) * 100);
    return Math.round(-100 / (decimal - 1));
}
/** Convert implied probability to American odds (rounded). */
export function impliedToAmerican(prob) {
    if (prob <= 0 || prob >= 1) {
        throw new ParlayAPIError(`prob must be in (0, 1), got ${prob}`);
    }
    if (prob < 0.5)
        return Math.round((1 / prob - 1) * 100);
    return Math.round((-100 * prob) / (1 - prob));
}
/**
 * Remove the vig from a paired Over/Under (or Home/Away) market.
 * Returns [fairOverProb, fairUnderProb] summing to 1.0.
 *
 * Methods:
 *   "multiplicative" (default): each leg divided by the probability sum.
 *   "additive": distributes the vig equally across both legs.
 *   "power": logarithmic redistribution, better for skewed markets.
 */
export function devig(overPrice, underPrice, method = "multiplicative") {
    const pOver = americanToImplied(overPrice);
    const pUnder = americanToImplied(underPrice);
    const total = pOver + pUnder;
    if (total <= 0) {
        throw new ParlayAPIError(`invalid market: ${overPrice}/${underPrice}`);
    }
    if (method === "multiplicative") {
        return [pOver / total, pUnder / total];
    }
    if (method === "additive") {
        const halfVig = (total - 1) / 2;
        return [pOver - halfVig, pUnder - halfVig];
    }
    if (method === "power") {
        let lo = 0.5;
        let hi = 2.0;
        for (let i = 0; i < 40; i++) {
            const mid = (lo + hi) / 2;
            const s = Math.pow(pOver, mid) + Math.pow(pUnder, mid);
            if (s > 1)
                lo = mid;
            else
                hi = mid;
        }
        const k = (lo + hi) / 2;
        return [Math.pow(pOver, k), Math.pow(pUnder, k)];
    }
    throw new ParlayAPIError(`unknown devig method: ${String(method)}`);
}
/**
 * Percentage-point edge of a book price vs a fair probability.
 * Positive means the bet is +EV.
 */
export function edge(bookPrice, fairProb) {
    return fairProb - americanToImplied(bookPrice);
}
/**
 * Fractional Kelly stake as a fraction of bankroll. Returns 0 when the
 * bet is -EV. Default fraction is quarter Kelly.
 */
export function kellyStake(probWin, americanOdds, fraction = 0.25) {
    const b = americanToDecimal(americanOdds) - 1;
    if (b <= 0)
        return 0;
    const fullKelly = (probWin * b - (1 - probWin)) / b;
    return Math.max(0, fullKelly * fraction);
}
/* ------------------------------------------------------------------ */
/* Sport key aliases                                                  */
/* ------------------------------------------------------------------ */
/**
 * Short aliases for full sport keys (e.g. `nba` for `basketball_nba`).
 * People coming from the sandbox quickstart usually type the short form
 * first, so the client resolves these before the request goes out.
 */
export const SPORT_ALIASES = Object.freeze({
    nba: "basketball_nba",
    wnba: "basketball_wnba",
    ncaab: "basketball_ncaab",
    nfl: "americanfootball_nfl",
    ncaaf: "americanfootball_ncaaf",
    cfb: "americanfootball_ncaaf",
    mlb: "baseball_mlb",
    nhl: "icehockey_nhl",
    epl: "soccer_epl",
    mma: "mma",
    ufc: "mma_mixed_martial_arts",
});
/**
 * Resolve a short sport alias to its full sport key. The input is
 * lowercased first; unknown strings pass through untouched so new sport
 * keys added server-side never break.
 */
export function resolveSportKey(key) {
    const alias = key.toLowerCase();
    return Object.prototype.hasOwnProperty.call(SPORT_ALIASES, alias) ? SPORT_ALIASES[alias] : key;
}
/* ------------------------------------------------------------------ */
/* Client                                                             */
/* ------------------------------------------------------------------ */
export class ParlayAPI {
    /**
     * Accepts an options object or a bare key string:
     *
     *   new ParlayAPI()                        keyless: explore first
     *   new ParlayAPI("KEY")                   same as the Python SDK
     *   new ParlayAPI({ apiKey: "KEY" })       options form
     *   new ParlayAPI({ sandbox: true })       keyless synthetic data
     */
    constructor(options = {}) {
        this._lastQuota = null;
        const opts = typeof options === "string" ? { apiKey: options } : options;
        const envKey = typeof process !== "undefined" && process && process.env
            ? process.env.PARLAYAPI_KEY
            : undefined;
        this.apiKey = opts.apiKey ?? envKey ?? "";
        this.baseUrl = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\/+$/, "");
        this.timeout = opts.timeout ?? DEFAULT_TIMEOUT_MS;
        this.userAgent = opts.userAgent ?? DEFAULT_USER_AGENT;
        this.sandbox = opts.sandbox ?? false;
        this.toaCompat = opts.toaCompat ?? false;
        this.maxRetries = opts.maxRetries ?? 0;
        if (!Number.isSafeInteger(this.maxRetries) || this.maxRetries < 0) {
            throw new RangeError("maxRetries must be a non-negative safe integer");
        }
        this._fetch = opts.fetch ?? fetch;
    }
    /** The most recent x-requests-* headers parsed from a response. */
    get lastQuota() {
        return this._lastQuota;
    }
    /* ---------------- core HTTP plumbing ---------------- */
    buildUrl(path, params) {
        const search = new URLSearchParams();
        if (this.apiKey)
            search.set("apiKey", this.apiKey);
        for (const [key, value] of Object.entries(params ?? {})) {
            if (value === null || value === undefined || value === "")
                continue;
            if (Array.isArray(value)) {
                if (value.length === 0)
                    continue;
                search.set(key, value.join(","));
            }
            else if (typeof value === "boolean") {
                search.set(key, value ? "true" : "false");
            }
            else {
                search.set(key, String(value));
            }
        }
        const qs = search.toString();
        return `${this.baseUrl}${path}${qs ? `?${qs}` : ""}`;
    }
    async fetchOnce(url, method, jsonBody) {
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), this.timeout);
        try {
            const headers = { Accept: "application/json" };
            // Browsers refuse to set User-Agent; Node honors it.
            try {
                headers["User-Agent"] = this.userAgent;
            }
            catch {
                /* ignore */
            }
            const init = { method, signal: controller.signal, headers };
            if (jsonBody !== undefined) {
                headers["Content-Type"] = "application/json";
                init.body = JSON.stringify(jsonBody);
            }
            return await this._fetch(url, init);
        }
        catch (err) {
            throw new ParlayAPIError(`network error: ${String(err)}`);
        }
        finally {
            clearTimeout(timer);
        }
    }
    async request(path, params, method = "GET", jsonBody) {
        const url = this.buildUrl(path, params);
        for (let attempt = 0;; attempt++) {
            const response = await this.fetchOnce(url, method, jsonBody);
            this._lastQuota = {
                requestsUsed: headerInt(response, "x-requests-used"),
                requestsRemaining: headerInt(response, "x-requests-remaining"),
                requestsLast: headerInt(response, "x-requests-last"),
            };
            if (response.status === 429 && attempt < this.maxRetries) {
                const delay = retryDelayMs(response.headers.get("Retry-After"), attempt);
                if (delay !== null) {
                    await response.body?.cancel();
                    await new Promise(resolve => setTimeout(resolve, delay));
                    continue;
                }
            }
            if (!response.ok)
                throwForStatus(response.status, await response.text());
            return (await response.json());
        }
    }
    /** Resolve a data path, honoring sandbox and toaCompat modes. */
    sportPath(sportKey, suffix, opts = {}) {
        sportKey = resolveSportKey(sportKey);
        const tail = suffix ? `/${suffix}` : "";
        if (this.sandbox && opts.sandbox) {
            return `/v1/sandbox/sports/${sportKey}${tail}`;
        }
        if (this.toaCompat && opts.v4) {
            return `/v4/sports/${sportKey}${tail}`;
        }
        return `/v1/sports/${sportKey}${tail}`;
    }
    /* ---------------- core data (the-odds-api compatible) ---------------- */
    /**
     * List available sports and leagues. Keyless.
     * Each row has key, group, title, description, active.
     */
    sports() {
        if (this.sandbox)
            return this.request("/v1/sandbox/sports");
        if (this.toaCompat)
            return this.request("/v4/sports");
        return this.request("/v1/sports");
    }
    /**
     * Game odds for a sport across books. Markets accepts core keys
     * (h2h, spreads, totals, outrights) as a comma string or array.
     */
    odds(sportKey, options = {}) {
        const params = {
            regions: options.regions ?? "us",
            markets: options.markets ?? "h2h",
            oddsFormat: options.oddsFormat ?? "american",
            dateFormat: options.dateFormat,
            bookmakers: options.bookmakers,
            eventIds: options.eventIds,
            commenceTimeFrom: options.commenceTimeFrom,
            commenceTimeTo: options.commenceTimeTo,
            include_live: options.includeLive,
        };
        return this.request(this.sportPath(sportKey, "odds", { sandbox: true, v4: true }), params);
    }
    /** Upcoming events for a sport without odds. */
    events(sportKey, options = {}) {
        return this.request(this.sportPath(sportKey, "events", { sandbox: true, v4: true }), {
            dateFormat: options.dateFormat,
            commenceTimeFrom: options.commenceTimeFrom,
            commenceTimeTo: options.commenceTimeTo,
        });
    }
    /** Final and live scores. */
    scores(sportKey, options = {}) {
        return this.request(this.sportPath(sportKey, "scores", { sandbox: true, v4: true }), { daysFrom: options.daysFrom, dateFormat: options.dateFormat });
    }
    /* ---------------- historical ---------------- */
    /**
     * Historical odds snapshot for an ISO-8601 date. Closing-line history
     * goes back to 2005 for game lines.
     */
    historicalOdds(sportKey, date, options = {}) {
        sportKey = resolveSportKey(sportKey);
        const params = {
            date,
            regions: options.regions ?? "us",
            markets: options.markets ?? "h2h",
            oddsFormat: options.oddsFormat ?? "american",
        };
        if (this.toaCompat) {
            return this.request(`/v4/historical/sports/${sportKey}/odds`, params);
        }
        return this.request(`/v1/historical/sports/${sportKey}/odds`, params);
    }
    /**
     * Historical closing odds (game lines from 2005, props since 2022).
     * Filter by season, date range, bookmakers, or player.
     */
    closingOdds(sportKey, options = {}) {
        sportKey = resolveSportKey(sportKey);
        return this.request(`/v1/historical/sports/${sportKey}/closing-odds`, {
            markets: options.markets,
            bookmakers: options.bookmakers,
            season: options.season,
            date: options.date,
            dateFrom: options.dateFrom,
            dateTo: options.dateTo,
            player: options.player,
            oddsFormat: options.oddsFormat,
        });
    }
    /* ---------------- ParlayAPI extensions ---------------- */
    /**
     * Player prop snapshots across sources. Each row carries one
     * (book, player, market, line) combination with over/under prices
     * when paired. DFS pick'em props ship with line set even when
     * prices are null.
     */
    async props(sportKey, options = {}) {
        const raw = await this.request(this.sportPath(sportKey, "props", { sandbox: true }), {
            markets: options.markets,
            bookmakers: options.bookmakers,
            player: options.player,
            eventId: options.eventId,
            oddsFormat: options.oddsFormat,
            dfsOdds: options.dfsOdds,
            limit: options.limit,
            offset: options.offset,
        });
        // Some surfaces wrap the rows as { sport_key, count, props: [...] }.
        if (raw && !Array.isArray(raw) && Array.isArray(raw.props)) {
            return raw.props;
        }
        return raw;
    }
    /** Available prop market keys for a sport, with per-book coverage. */
    propMarkets(sportKey) {
        return this.request(`/v1/sports/${resolveSportKey(sportKey)}/props/markets`);
    }
    /** Futures and outright markets grouped by competition. */
    futures(sportKey) {
        return this.request(this.sportPath(sportKey, "futures", { sandbox: true }));
    }
    /**
     * Prediction-market prices (Kalshi, Polymarket) mapped onto the same
     * sport keys as the sportsbook endpoints.
     */
    predictionMarkets(sportKey, options = {}) {
        return this.request(`/v1/prediction-markets/${resolveSportKey(sportKey)}`, {
            sources: options.sources,
        });
    }
    /** Free-text search across prediction-market event markets. */
    searchPredictionMarkets(query, options = {}) {
        return this.request("/v1/prediction-markets/search", {
            q: query,
            sources: options.sources,
            limit: options.limit,
            min_volume: options.minVolume,
            sort: options.sort,
            include_closed: options.includeClosed,
        });
    }
    /* ---------------- value hunting ---------------- */
    /**
     * Guaranteed-profit arbitrage opportunities across books, including
     * 3-way (home/draw/away) soccer markets. minProfit is a percent.
     */
    arbitrage(sportKey, options = {}) {
        const params = { minProfit: options.minProfit ?? 0 };
        if (options.excludeExchanges)
            params.exclude_exchanges = true;
        if (options.markets)
            params.markets = options.markets;
        if (options.limit)
            params.limit = options.limit;
        return this.request(this.sportPath(sportKey, "arbitrage", { sandbox: true }), params);
    }
    /**
     * Positive-EV bets vs a sharp book's no-vig fair line (default
     * Pinnacle). minEdge is a percent, e.g. 3 for 3%.
     */
    ev(sportKey, options = {}) {
        const params = {
            sharpBook: options.sharpBook ?? "pinnacle",
            minEdge: options.minEdge ?? 2.0,
        };
        if (options.markets)
            params.markets = options.markets;
        if (options.limit)
            params.limit = options.limit;
        return this.request(this.sportPath(sportKey, "ev", { sandbox: true }), params);
    }
    /**
     * Consensus (average / best / worst) odds across all books, a sharp
     * baseline per (event, market, player, line).
     */
    consensus(sportKey, options = {}) {
        return this.request(this.sportPath(sportKey, "consensus", { sandbox: true }), { markets: options.markets });
    }
    /**
     * Cross-book middles: Over at a low line on one book, Under at a
     * higher line on another, with the window and per-$100 economics.
     */
    middles(sportKey, options = {}) {
        return this.request(`/v1/sports/${resolveSportKey(sportKey)}/middles`, {
            min_gap: options.minGap ?? 1.0,
            include_props: options.includeProps ?? true,
            markets: options.markets,
        });
    }
    /* ---------------- decision layer ---------------- */
    /**
     * Grade one bet in a single call: no-vig fair price, best bettable
     * book, your-price EV, optional Kelly stake, line movement, and a
     * BET / LEAN / FAIR / PASS call. Costs 5 credits.
     */
    verdict(options) {
        return this.request("/v1/verdict", {
            sport: resolveSportKey(options.sport),
            side: options.side,
            market: options.market ?? "h2h",
            home: options.home,
            away: options.away,
            event: options.event,
            team: options.team,
            player: options.player,
            line: options.line,
            book: options.book,
            price: options.price,
            region: options.region,
            books: options.books,
            bankroll: options.bankroll,
            kelly: options.kelly ?? 0.5,
            sharpBook: options.sharpBook ?? "pinnacle",
        });
    }
    /**
     * Grade a 2 to 12 leg parlay in one call: combined no-vig fair price,
     * the single best book for the slip, EV, weakest leg, and same-game
     * correlation warnings. Costs 10 credits.
     */
    parlayVerdict(legs, options = {}) {
        const body = {
            legs: legs.map(leg => ({ ...leg, sport: resolveSportKey(leg.sport) })),
        };
        if (options.region)
            body.region = options.region;
        if (options.books) {
            body.books = Array.isArray(options.books)
                ? options.books.join(",")
                : options.books;
        }
        if (options.book)
            body.book = options.book;
        if (options.stake !== undefined)
            body.stake = options.stake;
        if (options.bankroll !== undefined)
            body.bankroll = options.bankroll;
        if (options.kelly !== undefined)
            body.kelly = options.kelly;
        if (options.sharpBook)
            body.sharpBook = options.sharpBook;
        return this.request("/v1/parlay/verdict", undefined, "POST", body);
    }
    /**
     * The +EV bets worth making right now, ranked and scoped to books
     * you can bet at, plus edge alerts. Costs 10 credits.
     */
    bestBets(sportKey, options = {}) {
        return this.request(`/v1/sports/${resolveSportKey(sportKey)}/best-bets`, {
            region: options.region,
            books: options.books,
            limit: options.limit ?? 20,
            min_edge: options.minEdge ?? 2.0,
            min_books: options.minBooks ?? 4,
            markets: options.markets,
        });
    }
    /**
     * Remember which books/region you can bet at so verdict and bestBets
     * scope recommendations without repeating it every call. No credits.
     */
    setBettableBooks(options) {
        return this.request("/v1/verdict/prefs", { region: options.region, books: options.books }, "POST");
    }
    /** Return your saved book/region preference. No credits. */
    bettableBooks() {
        return this.request("/v1/verdict/prefs");
    }
    /** Current API key usage: tier, credits used/remaining/total. */
    usage() {
        return this.request("/v1/usage");
    }
    /* ---------------- streaming (Business tier and above) ---------------- */
    /**
     * Build the WebSocket URL for a sport's live odds stream. Connect with
     * any standard WS client. On connect the server sends the full current
     * snapshot, then pushes frames as prices change.
     *
     * WebSocket and SSE streaming require Business tier or above.
     */
    websocketUrl(sportKey) {
        sportKey = resolveSportKey(sportKey);
        const scheme = this.baseUrl.startsWith("https") ? "wss" : "ws";
        const host = this.baseUrl.split("://", 2)[1];
        const key = this.apiKey ? `?apiKey=${encodeURIComponent(this.apiKey)}` : "";
        return `${scheme}://${host}/ws/odds/${sportKey}${key}`;
    }
    /**
     * Async iterator over live odds updates via WebSocket. Requires
     * Business tier or above, and a runtime with a global WebSocket
     * (browsers, Node 22+, or pass one via options.webSocket).
     *
     *   for await (const frame of client.streamOdds("basketball_nba")) {
     *     console.log(frame);
     *   }
     */
    async *streamOdds(sportKey, options = {}) {
        const WS = options.webSocket ??
            (typeof globalThis !== "undefined" &&
                globalThis.WebSocket
                ? globalThis
                    .WebSocket
                : undefined);
        if (!WS) {
            throw new ParlayAPIError("no global WebSocket found: use a browser, Node 22+, or pass options.webSocket");
        }
        const ws = new WS(this.websocketUrl(sportKey));
        await new Promise((resolve, reject) => {
            ws.onopen = () => resolve();
            ws.onerror = () => reject(new ParlayAPIError("websocket connect failed"));
        });
        if (options.eventId) {
            ws.send(JSON.stringify({ type: "subscribe", event_id: options.eventId }));
        }
        const queue = [];
        let notify = null;
        let done = false;
        ws.onmessage = (event) => {
            const data = typeof event.data === "string" ? event.data : String(event.data);
            try {
                queue.push(JSON.parse(data));
            }
            catch {
                queue.push({ raw: data });
            }
            if (notify) {
                const n = notify;
                notify = null;
                n();
            }
        };
        const finish = () => {
            done = true;
            if (notify) {
                const n = notify;
                notify = null;
                n();
            }
        };
        ws.onclose = finish;
        ws.onerror = finish;
        try {
            while (!done || queue.length > 0) {
                if (queue.length === 0) {
                    await new Promise((resolve) => {
                        notify = resolve;
                    });
                    continue;
                }
                while (queue.length > 0) {
                    yield queue.shift();
                }
            }
        }
        finally {
            try {
                ws.close();
            }
            catch {
                /* ignore */
            }
        }
    }
}
/* ---------------- math helpers as statics (Python SDK parity) ------- */
ParlayAPI.americanToImplied = americanToImplied;
ParlayAPI.americanToDecimal = americanToDecimal;
ParlayAPI.decimalToAmerican = decimalToAmerican;
ParlayAPI.impliedToAmerican = impliedToAmerican;
ParlayAPI.devig = devig;
ParlayAPI.marketHold = marketHold;
ParlayAPI.edge = edge;
ParlayAPI.kellyStake = kellyStake;
/* ------------------------------------------------------------------ */
/* Internals                                                          */
/* ------------------------------------------------------------------ */
// A longer server pause is a stop condition. Retrying early would ignore it.
function retryDelayMs(header, attempt) {
    const maxWait = 30000;
    const value = header?.trim() ?? "";
    let requested = NaN;
    if (/^\d+$/.test(value)) {
        requested = Number(value) * 1000;
    }
    else if (/^(Mon|Tue|Wed|Thu|Fri|Sat|Sun)/i.test(value)) {
        requested = Date.parse(value) - Date.now();
    }
    if (!Number.isNaN(requested)) {
        return requested > maxWait ? null : Math.max(0, requested);
    }
    const backoff = 500 * 2 ** Math.min(attempt, 6);
    return Math.min(maxWait, backoff + Math.floor(Math.random() * 250));
}
function headerInt(response, name) {
    const raw = response.headers.get(name);
    if (raw === null)
        return null;
    const parsed = Number.parseInt(raw, 10);
    return Number.isNaN(parsed) ? null : parsed;
}
function isRecord(value) {
    return value !== null && typeof value === "object" && !Array.isArray(value);
}
function throwForStatus(status, raw) {
    let code;
    let message = raw;
    try {
        const body = JSON.parse(raw);
        const detail = isRecord(body) ? body.detail ?? body : body;
        code = isRecord(detail) ? detail.error : undefined;
        message = isRecord(detail) ? detail.message : detail;
        if (typeof message !== "string" && isRecord(body))
            message = body.message;
    }
    catch {
        // Gateways can return plain text.
    }
    const msg = typeof message === "string" && message ? message : `HTTP ${status}`;
    if (status === 401)
        throw new InvalidAPIKeyError(msg);
    if (status === 403) {
        if (code === "OUT_OF_USAGE_CREDITS" || code === "CREDIT_LIMIT_REACHED") {
            throw new CreditLimitExceededError(msg);
        }
        const generic = code == null || code === "FORBIDDEN";
        if (generic && /^(credit limit exceeded|monthly credit limit reached|insufficient credits|out of credits|credit quota exceeded|credits exhausted)/i.test(msg)) {
            throw new CreditLimitExceededError(msg);
        }
        throw new TierGatedError(msg);
    }
    if (status === 429)
        throw new RateLimitedError(msg);
    throw new ParlayAPIError(msg === `HTTP ${status}` ? msg : `HTTP ${status}: ${msg}`, status);
}
/** Drop-in alias for the-odds-api migrations. */
export { ParlayAPI as OddsAPI };
export default ParlayAPI;
