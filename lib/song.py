class Song:
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    artist_count = artists_count
    songs = []

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        type(self).add_song_to_count()
        type(self).add_to_genres(genre)
        type(self).add_to_artists(artist)
        type(self).add_to_genre_count(genre)
        type(self).add_to_artists_count(artist)
        type(self).songs.append(self)

    def __repr__(self):
        return f"Song(name={self.name!r}, artist={self.artist!r}, genre={self.genre!r})"

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
        cls.artists_count = cls.artist_count
