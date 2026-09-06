import pytest
from hello_cli import main


def test_normal(capsys):
    assert main(["--minutes", "90"]) == 0
    assert capsys.readouterr().out == "1.50 saat\n"


@pytest.mark.parametrize("argv", [[], ["--minutes", "-1"], ["--minutes", "abc"]])
def test_invalid(argv):
    with pytest.raises(SystemExit) as error:
        main(argv)
    assert error.value.code == 2
