import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _


# ---------------------------
# МИКСИНЫ
# ---------------------------

class UUIDMixin(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class TimeStampedMixin(models.Model):
    created = models.DateTimeField(_('created'), auto_now_add=True)
    modified = models.DateTimeField(_('modified'), auto_now=True)

    class Meta:
        abstract = True


# ---------------------------
# ОСНОВНЫЕ МОДЕЛИ
# ---------------------------

class Genre(UUIDMixin, TimeStampedMixin):
    name = models.CharField(_('name'), max_length=255)
    description = models.TextField(_('description'), blank=True, null=True)

    class Meta:
        db_table = 'content"."genre'
        verbose_name = _('Жанр')
        verbose_name_plural = _('Жанры')

    def __str__(self):
        return self.name


class Person(UUIDMixin, TimeStampedMixin):
    full_name = models.CharField(_('full name'), max_length=255)

    class Meta:
        db_table = 'content"."person'
        verbose_name = _('Персона')
        verbose_name_plural = _('Персоны')

    def __str__(self):
        return self.full_name


class FilmType(models.TextChoices):
    MOVIE = 'movie', _('movie')
    TV_SHOW = 'tv_show', _('tv show')


class FilmWork(UUIDMixin, TimeStampedMixin):
    title = models.CharField(_('title'), max_length=255)
    description = models.TextField(_('description'), blank=True, null=True)
    creation_date = models.DateField(_('creation_date'), blank=True, null=True)
    certificate = models.TextField(_('certificate'), blank=True, null=True)
    file_path = models.CharField(_('file_path'), max_length=255, blank=True, null=True)
    rating = models.FloatField(_('rating'), blank=True, null=True)
    type = models.CharField(_('type'), max_length=20, choices=FilmType.choices)

    genres = models.ManyToManyField('Genre', through='GenreFilmWork')
    persons = models.ManyToManyField('Person', through='PersonFilmWork')

    class Meta:
        db_table = 'content"."film_work'
        verbose_name = _('Кинопроизведение')
        verbose_name_plural = _('Кинопроизведения')

    def __str__(self):
        return self.title


# ---------------------------
# M2M ПРОМЕЖУТОЧНЫЕ ТАБЛИЦЫ
# ---------------------------

class GenreFilmWork(UUIDMixin):
    film_work = models.ForeignKey('FilmWork', on_delete=models.CASCADE)
    genre = models.ForeignKey('Genre', on_delete=models.CASCADE)
    created = models.DateTimeField(_('created'), auto_now_add=True)

    class Meta:
        db_table = 'content"."genre_film_work'
        verbose_name = _('Жанр фильма')
        verbose_name_plural = _('Жанры фильма')
        constraints = [
            models.UniqueConstraint(
                fields=['film_work', 'genre'],
                name='genre_film_work_film_genre_idx',
            )
        ]


class PersonFilmWork(UUIDMixin):
    film_work = models.ForeignKey('FilmWork', on_delete=models.CASCADE)
    person = models.ForeignKey('Person', on_delete=models.CASCADE)
    role = models.CharField(_('role'), max_length=128)
    created = models.DateTimeField(_('created'), auto_now_add=True)

    class Meta:
        db_table = 'content"."person_film_work'
        verbose_name = _('Участник фильма')
        verbose_name_plural = _('Участники фильма')
        constraints = [
            models.UniqueConstraint(
                fields=['film_work', 'person', 'role'],
                name='person_film_work_film_person_role_idx',
            )
        ]
