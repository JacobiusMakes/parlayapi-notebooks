<?php
/**
 * Plugin Name: Sports Copy Desk
 * Description: Check a full-game basketball moneyline against an assignment and its deadline in the WordPress dashboard.
 * Version: 1.0.0
 * Requires at least: 6.0
 * Requires PHP: 7.4
 * Author: ParlayAPI
 * License: MIT
 */
defined( 'ABSPATH' ) || exit;

function parlayapi_scd_add_page() {
	$hook = add_management_page( 'Sports Copy Desk', 'Sports Copy Desk', 'edit_others_posts', 'sports-copy-desk', 'parlayapi_scd_render' );
	if ( $hook ) {
		add_action( 'load-' . $hook, 'parlayapi_scd_assets' );
	}
}
add_action( 'admin_menu', 'parlayapi_scd_add_page' );

function parlayapi_scd_assets() {
	wp_enqueue_script( 'parlayapi-scd', plugins_url( 'desk.js', __FILE__ ), array(), '1.0.0', true );
	wp_enqueue_style( 'parlayapi-scd', plugins_url( 'desk.css', __FILE__ ), array(), '1.0.0' );
}

function parlayapi_scd_fields( $prefix, $fields ) {
	foreach ( $fields as $key => $label ) {
		$id = 'scd-' . $prefix . '-' . $key;
		printf( '<label for="%1$s">%2$s</label><input id="%1$s" type="text" autocomplete="off" spellcheck="false" />', esc_attr( $id ), esc_html( $label ) );
	}
}

function parlayapi_scd_render() {
	if ( ! current_user_can( 'edit_others_posts' ) ) {
		wp_die( esc_html__( 'You need editorial access to use this tool.' ) );
	}
	?>
	<div class="wrap" id="parlayapi-scd">
		<h1>Sports Copy Desk</h1>
		<p class="scd-lead">The Owls play the Peaks twice this week. You have one price and a deadline. Does this quote belong in tonight’s story?</p>
		<p>Compare one full-game basketball moneyline, including overtime, using event IDs, team names and book names from the same source. Enter UTC times as <code>YYYY-MM-DDTHH:MM:SSZ</code>. The deadline is the instant your desk needed the quote.</p>
		<div id="scd-edit" hidden>
			<label for="scd-case">Load a fictional assignment</label>
			<select id="scd-case">
				<option value="match">The opening tip</option>
				<option value="rematch">Same teams, different game</option>
				<option value="late">A quote arrives after deadline</option>
				<option value="clock">A quote with no market timestamp</option>
			</select>
			<button type="button" id="scd-reset" class="button">Reload example</button>
			<div class="scd-columns">
				<fieldset><legend>What the story needs</legend>
				<?php parlayapi_scd_fields( 'brief', array( 'event' => 'Source event ID', 'team' => 'Team to win', 'book' => 'Bookmaker', 'deadline' => 'Copy deadline (UTC)' ) ); ?>
				</fieldset>
				<fieldset><legend>What the source recorded</legend>
				<?php parlayapi_scd_fields( 'quote', array( 'event' => 'Source event ID', 'team' => 'Team to win', 'book' => 'Bookmaker', 'price' => 'American price, including sign', 'updated' => 'Market update (UTC)', 'received' => 'Received at the desk (UTC)' ) ); ?>
				</fieldset>
			</div>
			<div id="scd-verdict" role="status" aria-live="polite" aria-atomic="true">
				<h2 id="scd-status"></h2><p id="scd-detail"></p>
			</div>
		</div>
		<noscript><p>Enable JavaScript to edit the records. In the opening example, the market stamp is 19:59:30 UTC and the desk receives it at 19:59:55. At the 20:00:00 deadline, the reported price is 30 seconds old and has been at the desk for five seconds.</p></noscript>
		<p>The examples use fictional teams, books and prices. Edits stay in this page. <a href="https://jacobiusmakes.github.io/parlayapi-notebooks/sports-copy-desk/">Read the field guide and scoring examples</a>.</p>
	</div>
	<?php
}
