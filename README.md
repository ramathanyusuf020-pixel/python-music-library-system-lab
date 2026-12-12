# Music Library Song Class

A small Python lab demonstrating inheritance concepts, class attributes, and class methods. The `Song` class stores song details and maintains library-wide counts for songs, artists, and genres.

## Features

- Create songs with a name, artist, and genre.
- Inspect every created song through `Song.songs`.
- Track the total song count and unique artist and genre lists.
- Count songs by artist and genre.
- Keep the aggregates updated automatically when a song is created.

## Setup

The project has no runtime dependencies. The `Pipfile` specifies Python 3.8.13 and includes pytest for running tests.

```bash
python3.8 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

## Usage

From the repository root:

```python
from lib.song import Song

Song("99 Problems", "Jay Z", "Rap")
Song("Halo", "Beyonce", "Pop")
Song("Encore", "Jay Z", "Rap")

for song in Song.songs:
    print(song)

print(Song.count)           # 3
print(Song.artists)         # ['Jay Z', 'Beyonce']
print(Song.genres)          # ['Rap', 'Pop']
print(Song.genre_count)     # {'Rap': 2, 'Pop': 1}
print(Song.artists_count)   # {'Jay Z': 2, 'Beyonce': 1}
```

`Song.artist_count` is also available as a singular-name compatibility alias. `Song.songs` contains the created song objects, whose readable representation includes their name, artist, and genre.

## Tests

Run the test suite from the repository root:

```bash
pytest -q
```

## Contributing

Create a feature branch, make and test your change, then push the branch and open a pull request for review. Merge only after review.

```bash
git switch -c feature/short-description
git add README.md lib/song.py lib/testing/song_test.py
git commit -m "Describe the change"
git push -u origin feature/short-description
gh pr create --base main --head feature/short-description
```

This is a Python library without a graphical interface, so a UI screenshot is not applicable; the runnable example above demonstrates its output. Check that a branch is merged before deleting it, and remove remote branches only when you have confirmed they are stale.