"""Unit Tests for importphotos.helpers.* modules."""
import argparse
import datetime

import pytest
from tabulate import tabulate

import importphotos.helpers.cli

@pytest.fixture(autouse=True)
def terminal_width(monkeypatch):
    """The expected lines below are 86 wide, one less than the terminal."""
    monkeypatch.setenv("COLUMNS", "87")

def test_find_last_space():
    """Test the _find_last_space function."""
    assert importphotos.helpers.cli.find_last_space('This is a test', 15) == 13
    assert importphotos.helpers.cli.find_last_space('This is a test', 10) == 9
    assert importphotos.helpers.cli.find_last_space('This is a test', 5) == 4
    assert importphotos.helpers.cli.find_last_space('This is a test', 3) == 2
    assert importphotos.helpers.cli.find_last_space('This is a test', 1) == 0

def test_print_banner(capsys):
    """Test the print_banner function."""
    importphotos.helpers.cli.print_banner('John Doe', 1.0)
    captured = capsys.readouterr()
    assert "####################################################################################" in captured.out
    assert "  _____                              _____                            _             " in captured.out
    assert " |_   _|                            |_   _|                          | |            " in captured.out
    assert "   | |  _ __ ___   __ _  __ _  ___    | |  _ __ ___  _ __   ___  _ __| |_ ___ _ __  " in captured.out
    assert "   | | | '_ ` _ \ / _` |/ _` |/ _ \   | | | '_ ` _ \| '_ \ / _ \| '__| __/ _ \ '__| " in captured.out
    assert "  _| |_| | | | | | (_| | (_| |  __/  _| |_| | | | | | |_) | (_) | |  | ||  __/ |    " in captured.out
    assert " |_____|_| |_| |_|\__,_|\__, |\___| |_____|_| |_| |_| .__/ \___/|_|   \__\___|_|    " in captured.out
    assert "                         __/ |                      | |                             " in captured.out
    assert "                        |___/                       |_|                             " in captured.out
    assert "####################################################################################" in captured.out
    assert "Author: John Doe" in captured.out
    assert "Version 1.0" in captured.out
    assert "####################################################################################" in captured.out

def test_print_header(capsys):
    """Test the print_header function."""
    importphotos.helpers.cli.print_header('This is a test', 2)
    captured = capsys.readouterr()
    assert "#####################################################################################" in captured.out
    assert "This is a test" in captured.out
    assert "#####################################################################################" in captured.out
    importphotos.helpers.cli.print_header('This is a test', 1)
    captured = capsys.readouterr()
    print(captured.out)
    assert "################################### This is a test ###################################" in captured.out

def test_print_message(capsys):
    """Test the print_message function."""
    importphotos.helpers.cli.print_message('This is a test')
    captured = capsys.readouterr()
    assert captured.out == r"""# This is a test                                                                     #
"""

def test_print_done(capsys):
    """Test the print_done function."""
    importphotos.helpers.cli.print_done()
    captured = capsys.readouterr()
    assert """################################### DONE! ###################################""" in captured.out

def test_print_table(mocker, capsys):
    """Test the print_table function."""
    importphotos.helpers.cli.print_table(['Header 1', 'Header 2'], [['Row 1-1', 'Row 1-2'], ['Row 2-1', 'Row 2-2']])
    captured = capsys.readouterr()
    assert "# +------------+------------+" in captured.out
    assert "# | Header 1   | Header 2   |" in captured.out
    assert "# +============+============+" in captured.out
    assert "# | Row 1-1    | Row 1-2    |" in captured.out
    assert "# +------------+------------+" in captured.out
    assert "# | Row 2-1    | Row 2-2    |" in captured.out
    assert "# +------------+------------+" in captured.out

    headers = ['Header 1' * 60, 'Header 2']
    rows = [['Row 1-1', 'Row 1-2'], ['Row 2-1', 'Row 2-2']]
    importphotos.helpers.cli.print_table(headers, rows)
    captured = capsys.readouterr()
    assert captured.out == tabulate(rows, headers, tablefmt="grid") + '\n'

def test_print_dict(capsys):
    """Test the print_dict function."""
    importphotos.helpers.cli.print_dict({'key1': 'value1', 'key2': 'value2'})
    captured = capsys.readouterr()
    assert captured.out == r"""# key1 # value1                                                                      #
# key2 # value2                                                                      #
"""

def test_print_progress_bar(capsys, monkeypatch):
    """Test the print_progress_bar function."""
    # The bar fills the whole terminal, and these were written for 86 columns.
    monkeypatch.setenv("COLUMNS", "86")
    importphotos.helpers.cli.print_progress_bar(0, 10, length=10)
    captured = capsys.readouterr()
    assert "\r#  |--------------------------------------------------------------------------| 0.0% #\r" in captured.out
    importphotos.helpers.cli.print_progress_bar(5, 10, length=10)
    captured = capsys.readouterr()
    assert "\r#  |████████████████████████████████████-------------------------------------| 50.0% #\r" in captured.out
    importphotos.helpers.cli.print_progress_bar(10, 10, length=10)
    captured = capsys.readouterr()
    assert "\r#  |████████████████████████████████████████████████████████████████████████| 100.0% #\r\n" in captured.out

def test_input_yes_no(mocker, capsys):
    """Test the input_yes_no function."""
    mocker.patch('builtins.input', return_value=None)
    assert importphotos.helpers.cli.input_yes_no('Are you sure?') is False
    mocker.patch('builtins.input', return_value='y')
    assert importphotos.helpers.cli.input_yes_no('Are you sure?') is True
    mocker.patch('builtins.input', return_value='n')
    assert importphotos.helpers.cli.input_yes_no('Are you sure?') is False
    mocker.patch('builtins.input', side_effect=['a', 'y'])
    assert importphotos.helpers.cli.input_yes_no('Are you sure?') is True
    captured = capsys.readouterr()
    assert captured.out == 'Please enter Y or N\n'

def test_input_date(mocker, capsys):
    """Test the input_date function."""
    mocker.patch('builtins.input', return_value=None)
    assert importphotos.helpers.cli.input_date('Enter a date') is None
    mocker.patch('builtins.input', return_value='2021-01-01:00:00:00')
    assert importphotos.helpers.cli.input_date('Enter a date') == datetime.datetime.fromisoformat('2021-01-01:00:00:00')
    mocker.patch('builtins.input', side_effect=['2021-01-32','2021-01-01:00:00:00'])
    assert importphotos.helpers.cli.input_date('Enter a date') == datetime.datetime.fromisoformat('2021-01-01:00:00:00')
    captured = capsys.readouterr()
    assert captured.out == 'Please enter a valid date in the format YYYY-MM-DD:HH:mm:ss\n'

def test_input_custom(mocker, capsys):
    """Test the input_custom function."""
    mocker.patch('builtins.input', return_value=None)
    assert importphotos.helpers.cli.input_custom('Enter a date', lambda x:x, "Help text") is None
    def throw_error(x):
        if x == 'error':
            raise argparse.ArgumentTypeError(x)
        return x
    mocker.patch('builtins.input', side_effect=['error', 'hi'])
    assert importphotos.helpers.cli.input_custom('Enter a value', throw_error, 'Help text') == 'hi'
    captured = capsys.readouterr()
    assert captured.out == 'Help text\n'
