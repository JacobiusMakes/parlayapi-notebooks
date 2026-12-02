"""Open the distributed lesson in Orange and check the results shown to a learner."""
from pathlib import Path
import math
import tempfile
import time
import zipfile

from AnyQt.QtCore import QCoreApplication, QEvent
from AnyQt.QtWidgets import QApplication
from Orange.widgets.data import owcsvimport, owmergedata, owtable
from orangecanvas.registry import WidgetRegistry
from orangecanvas.scheme.readwrite import scheme_load
from orangewidget.workflow.discovery import widget_desc_from_module
from orangewidget.workflow.widgetsscheme import WidgetsScheme


def wait_for(condition, description):
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        QCoreApplication.processEvents()
        if condition():
            return
        time.sleep(0.02)
    raise AssertionError(description)


def teams(table):
    values = table.get_column("team")
    return [None if v is None or v == "" or isinstance(v, float) and math.isnan(v) else str(v)
            for v in values]


def verify(folder):
    app = QApplication.instance() or QApplication([])
    registry = WidgetRegistry()
    for module in [owcsvimport, owmergedata, owtable]:
        registry.register_widget(widget_desc_from_module(module))
    scheme = WidgetsScheme(env={"basedir": str(folder)})
    try:
        with (folder / "team-joins.ows").open("rb") as stream:
            scheme_load(scheme, stream, registry)
        assert len(scheme.nodes) == 4 and len(scheme.links) == 3
        widgets = {node.title: scheme.widget_for_node(node) for node in scheme.nodes}
        join = widgets["Merge Data"]
        display = widgets["Inspect joined teams"]
        wait_for(lambda: join.data is not None and join.extra_data is not None,
                 "The workflow-relative CSVs did not reach Merge Data")
        assert len(join.data) == 5 and len(join.extra_data) == 4
        assert join.merging == join.LeftJoin

        def match(columns):
            pairs = [(owmergedata.INDEX, owmergedata.INDEX)] if not columns else [
                (join.data.domain[key], join.extra_data.domain[key]) for key in columns]
            join.attr_boxes.set_state(pairs)
            join.attr_boxes.emit_list()
            join.commit.now()

        indexed = ["Oaks", "Ravens", "Bears", "Wolves", None]
        match([])
        wait_for(lambda: display.input is not None and teams(display.input.table) == indexed,
                 "Row-index teams differed from the answer key")
        for ambiguous in ["display_name", "player_id"]:
            match([ambiguous])
            wait_for(lambda: display.input is None, "Ambiguous rows reached Data Table")
            assert join.Error.nonunique_right_matched.is_shown() or join.Error.nonunique_right.is_shown()
        correct = ["Bears", "Ravens", "Bears", "Oaks", None]
        match(["event_id", "player_id"])
        wait_for(lambda: display.input is not None and teams(display.input.table) == correct,
                 "Composite-key teams differed from the answer key")
        assert list(display.input.table.get_column("observation_id")) == ["O1","O2","O3","O4","O5"]
        print("Verified portable CSV imports, four widgets, two rejected ambiguous keys and all five displayed teams.")
    finally:
        QCoreApplication.sendEvent(scheme, QEvent(QEvent.Close))
        app.processEvents()


if __name__ == "__main__":
    source = Path(__file__).resolve().parent
    package = source.parents[1] / "docs/downloads/orange-join-workshop.zip"
    with tempfile.TemporaryDirectory() as temporary:
        with zipfile.ZipFile(package) as archive:
            assert set(archive.namelist()) == {"observations.csv", "rosters.csv", "team-joins.ows", "README.md", "instructor.md"}
            for name in archive.namelist():
                assert archive.read(name) == (source / name).read_bytes()
            archive.extractall(temporary)
        verify(Path(temporary))
