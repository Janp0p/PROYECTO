from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea o actualiza las cuentas de prueba: admin (superuser) y usuario1 (normal).'

    def handle(self, *args, **options):
        admin_user, created_admin = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@motoverse.local'},
        )
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.set_password('Admin01')
        admin_user.save()

        normal_user, created_normal = User.objects.get_or_create(
            username='usuario1',
            defaults={'email': 'usuario1@motoverse.local'},
        )
        normal_user.is_staff = False
        normal_user.is_superuser = False
        normal_user.set_password('User01')
        normal_user.save()

        self.stdout.write(
            self.style.SUCCESS(
                f"Admin 'admin' ({'creado' if created_admin else 'actualizado'}) - staff=True, superuser=True"
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"Usuario 'usuario1' ({'creado' if created_normal else 'actualizado'}) - staff=False, superuser=False"
            )
        )
