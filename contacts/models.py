from django.db import models

class Contact(models.Model):
    last_name = models.CharField("Фамилия", max_length=50)
    first_name = models.CharField("Имя", max_length=50)
    middle_name = models.CharField("Отчество", max_length=50, blank=True)
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("E-mail")
    photo = models.ImageField("Фото", upload_to='photos/', blank=True, null=True)
    birthday = models.DateField("Дата рождения")

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
