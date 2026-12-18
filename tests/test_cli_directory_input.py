"""The four trace-reading subcommands refuse a directory input identically.

`canary` gained the refusal in the fix for #21; `monitor`, `provenance` and
`report` kept dying on `IsADirectoryError` until #45. A directory named like
a trace file is a plausible mount layout, so these lock the shared refusal
in for every command that reads a trace.
"""
from toxindb.cli import main


def _directory_fixture(tmp_path):
    directory = tmp_path / "traces.jsonl"
    directory.mkdir()
    (directory / "trace.jsonl").write_text('{"type": "query", "query_id": "q1", '
                                            '"query_text": "hi", "timestamp": 1.0}\n')
    return directory


def _refusal(command, tmp_path, capsys):
    directory = _directory_fixture(tmp_path)
    rc = main([command, str(directory)])
    captured = capsys.readouterr()
    return rc, captured.err


def test_monitor_refuses_a_directory(tmp_path, capsys):
    rc, err = _refusal("monitor", tmp_path, capsys)
    assert rc == 1
    assert "is a directory, not a trace file" in err
    assert "Traceback" not in err


def test_provenance_refuses_a_directory(tmp_path, capsys):
    rc, err = _refusal("provenance", tmp_path, capsys)
    assert rc == 1
    assert "is a directory, not a trace file" in err


def test_report_refuses_a_directory(tmp_path, capsys):
    rc, err = _refusal("report", tmp_path, capsys)
    assert rc == 1
    assert "is a directory, not a trace file" in err


def test_canary_refusal_still_holds(tmp_path, capsys):
    rc, err = _refusal("canary", tmp_path, capsys)
    assert rc == 1
    assert "is a directory, not a trace file" in err


def test_monitor_missing_file_message_unchanged(capsys):
    rc = main(["monitor", "definitely-not-here.jsonl"])
    captured = capsys.readouterr()
    assert rc == 1
    assert "no trace file specified" in captured.err
