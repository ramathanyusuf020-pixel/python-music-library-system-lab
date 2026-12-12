#!/usr/bin/env python3

from song import Song

Song.count = 0
Song.genre_count = {}
Song.artist_count = {}

class TestSong:
    '''Class "Song" in song.py'''

    Song("99 Problems", "Jay Z", "Rap")
    Song("Halo", "Beyonce", "Pop")
    Song("Smells Like Teen Spirit", "Nirvana", "Rock")

    def test_saves_name_artist_genre(self):
        '''instantiates with a name, artist, and genre.'''
        out_of_touch = Song("Out of Touch", "Hall and Oates", "Pop")
        assert(out_of_touch.name == "Out of Touch")
        assert(out_of_touch.artist == "Hall and Oates")
        assert(out_of_touch.genre == "Pop")

    def test_has_song_count(self):
        '''counts the total number of Song objects.'''
        assert(Song.count == 4)
        Song("Sara Smile", "Hall and Oates", "Pop")
        assert(Song.count == 5)

    def test_has_genres(self):
        '''keeps track of all Song genres.'''
        assert("Rap" in Song.genres)
        assert("Pop" in Song.genres)
        assert("Rock" in Song.genres)

    def test_has_artists(self):
        '''keeps track of all Song artists.'''
        assert("Jay Z" in Song.artists)
        assert("Beyonce" in Song.artists)
        assert("Hall and Oates" in Song.artists)
        
    def test_has_genre_count(self):
        '''keeps count of Songs for each genre.'''
        assert(Song.genre_count["Rap"] == 1)
        assert(Song.genre_count["Pop"] == 3)
        assert(Song.genre_count["Rock"] == 1)

    def test_has_artist_count(self):
        '''keeps count of Songs for each artist.'''
        assert(Song.artist_count["Jay Z"] == 1)
        assert(Song.artist_count["Beyonce"] == 1)
        assert(Song.artist_count["Nirvana"] == 1)
        assert(Song.artist_count["Hall and Oates"] == 2)

    def test_lists_songs_and_keeps_unique_aggregates(self):
        '''stores readable songs and counts duplicates without duplicate labels.'''
        first = Song("Library Test One", "Library Test Artist", "Library Test Genre")
        Song("Library Test Two", "Library Test Artist", "Library Test Genre")

        assert first in Song.songs
        assert repr(first) == (
            "Song(name='Library Test One', artist='Library Test Artist', "
            "genre='Library Test Genre')"
        )
        assert Song.genres.count("Library Test Genre") == 1
        assert Song.artists.count("Library Test Artist") == 1
        assert Song.genre_count["Library Test Genre"] == 2
        assert Song.artists_count["Library Test Artist"] == 2
        assert len(Song.songs) == Song.count