from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class Author(AbstractUser):
    email = models.EmailField(
        _('メールアドレス'),
        max_length=255,
        null=False,
        blank=False,
        unique=True,
    )
    username = models.CharField(
        _('ユーザー名'),
        max_length=50,
        null=False,
        blank=False,
        unique=False,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        db_table = "author"