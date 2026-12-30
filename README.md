Import Photos
=============
[![Tests](https://github.com/thomassouthcott/import-photos/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/thomassouthcott/import-photos/actions/workflows/tests.yml)

<i>A Python tool for importing photos from a SD / Camera / Phone. </i>

Sync photos from source folder to destination folder, examines EXIF data for date taken. Optionally can filter by timestamp and sort into folders by year-month.

More about it: [hotdog.studio/side-quests/import-photos](https://hotdog.studio/side-quests/import-photos).

## Installation
Edit importphotos/config.ini.
<b>Example Config</b> - <i>config.ini</i>

    source_dir = D:\DCIM\
    destination_dir = C:\Users\thomassouthcott\Pictures\Camera Roll
    file_types = .jpg .jpeg .png .cr2 .arw .mp4

Then install with pip. (Remember to check privileges)

    $ pip install .

Or run the folder with python

    $ python import-photos-dir
    
## Usage

    $ import_photos [-h] [-r] [-m] [-s start-dtm end-dtm] [-i] [-e EXTENSION [EXTENSION ...]] [--version] [-p PATH]
                        [-o DESTINATION] [-d] [-w] [-v]
                        [foldername]
### Positional Arguments
<b><i>Optional</i></b>
Name of the sub-folder to copy files to. If not provided, will sort by year-month.

    foldername

### Options
<b><i>All Optional</i></b>
| Option | Description |
| ------ | ----------- |
|  <i>-h, --help</i>          |  show the help message and exit |
  <i>-r, --recursive</i>      | Recursively search for files in subfolders of source folder. |
  <i>-m, --move </i>          | Deletes source files after copying. |
  <i>-s, --date-search start-dtm end-dtm</i> | Filter source files by start and end date. ISOformat - YYYY-MM-DD:HH:mm:ss |
  <i>-i, --interactive</i>    | Interactive mode.
  <i>-e, --extension EXTENSION [EXTENSION ...]</i>| File extension to search for in source folder. |
  <i>--version</i>            | show program's version number and exit |
  <i>-p, --path PATH</i> | Path to source folder. |
  <i>-o, --destination DESTINATION</i> | Path to destination folder. |
  <i>-d, --dry-run</i>        | Dry run. Does not copy files. |
  <i>-w, --overwrite </i>     | Overwrite files in destination folder. |
  <i>-v, --verbose </i>       | Verbose output. |

## Tests
The unit tests use pytest and pytest-mock:

- `tests/test_args.py`: the command line arguments and their defaults.
- `tests/test_config.py`: loading, checking and printing the configuration.
- `tests/test_helpers.py`: the terminal output and the input prompts.
- `tests/test_lib.py`: copying, deleting, filtering by date, sorting into year-month folders and reading the date a photo was taken.
- `tests/test_validators.py`: the checks on file extensions and paths.

`importphotos/main.py`, which ties these together, has no unit tests.

Mocks stand in for looking up, listing, copying and deleting files, for opening images and reading their dates, for keyboard input and, in some tests, for reading and checking the configuration. No photos are needed. The folders an import job copies into are created for real, so a run leaves some empty ones behind.

To run them, from the root of the repository:

    $ pip install ".[test]"
    $ coverage run -m pytest
    $ coverage report

GitHub Actions runs the same tests on Ubuntu and Windows, with Python 3.12 and 3.15, on every push to `master`, on every pull request and when started by hand. Each run shows the coverage table in its summary and keeps the JUnit file and the HTML coverage report as artefacts. A run fails if a test fails or coverage is under 73%.

## Special Thanks
Here are some useful projects and answers I found that helped me out. Thank you.
[wimglenn/JonnyDep](https://github.com/wimglenn/johnnydep)
[greenstick/print-progress-auto.py](https://gist.github.com/greenstick/b23e475d2bfdc3a82e34eaa1f6781ee4)
