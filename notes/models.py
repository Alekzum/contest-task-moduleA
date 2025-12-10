from django.db import models
from enum import Enum
import re  # для проверки HEX значения


def hex_validator(value):
    # если значение не похоже на HEX-цвет, вызываем ошибку
    if not HEX_RE.fullmatch(value):
        raise ValueError("Invalid HEX")


# class NoteStatus(Enum):
#     DRAFT = "draft"
#     PUBLISHED = "published"
#     ARCHIVE = "archive"
NOTE_STATUSES = ["draft", "published", "archive"]


# Create your models here.
class Category(models.Model):
    name = models.CharField("название категории", max_length=30)
    description = models.CharField(
        "описание категории", max_length=100, default=""
    )
    color = models.TextField("цвет категории", validators=[hex_validator])

    def __str__(self):
        return self.name


class Note(models.Model):
    title = models.CharField("название заметки", max_length=50)
    content = models.TextField("содержимое заметки")
    # category = models.ManyToManyField("категория заметки", Category)
    status = models.TextChoices("статус заметки", NOTE_STATUSES)

    def __str__(self):
        return self.title


HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
