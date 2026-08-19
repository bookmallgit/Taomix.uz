from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="recipes"  
    )

    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="recipes/")
    time = models.PositiveIntegerField(help_text="Time in minutes")

    # Masalliqlar
    ingredients = models.TextField(
        verbose_name="Masalliqlar",
        blank=True,
        default=""
    )

    # Tayyorlash usuli
    steps = models.TextField(
        verbose_name="Tayyorlash usuli",
        blank=True,
        default=""
    )

    def __str__(self):
        return self.title