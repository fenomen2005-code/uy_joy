import uuid

from django.conf import settings
from django.db import models


class Uy(models.Model):
    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    TURLAR = [
        ('sotuv', 'Sotuv'),
        ('ijara', 'Ijara'),
    ]

    TUMANLAR = [
        ('mirobod', 'Mirobod'),
        ('yunusobod', 'Yunusobod'),
        ('chilonzor', 'Chilonzor'),
        ('sergeli', 'Sergeli'),
        ('yakkasaroy', 'Yakkasaroy'),
        ('shayxontohur', 'Shayxontohur'),
        ('bektemir', 'Bektemir'),
        ('mirzo-ulugbek', "Mirzo Ulug'bek"),
        ('olmazor', 'Olmazor'),
        ('uchtepa', 'Uchtepa'),
        ('yashnobod', 'Yashnobod'),
        ('yangihayot', 'Yangihayot'),
    ]

    egasi = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='uylar',
        null=True,
        blank=True,
    )
    tasdiqlangan = models.BooleanField(
        default=False,
        help_text="Admin tasdiqlasa, saytda chiqadi",
    )

    sarlavha = models.CharField(max_length=200)
    tuman = models.CharField(max_length=30, choices=TUMANLAR, blank=True)
    manzil = models.CharField(max_length=255)
    xonalar_soni = models.PositiveIntegerField(default=1)
    maydon = models.PositiveIntegerField(help_text="Maydon, m² da")
    narx = models.BigIntegerField(help_text="Narx, so'mda")
    turi = models.CharField(max_length=10, choices=TURLAR, default='sotuv')
    rasm = models.ImageField(upload_to='uylar/')
    tavsif = models.TextField(blank=True)
    yaratilgan = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-yaratilgan']
        verbose_name = "Uy"
        verbose_name_plural = "Uylar"

    def __str__(self):
        return self.sarlavha