from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Marca',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(max_length=60, unique=True)),
                ('nombre', models.CharField(max_length=100)),
                ('emoji', models.CharField(default='🏍️', max_length=10)),
                ('categoria', models.CharField(max_length=120)),
                ('descripcion', models.TextField(blank=True)),
                ('es_moto', models.BooleanField(default=True)),
            ],
            options={
                'verbose_name': 'Marca',
                'verbose_name_plural': 'Marcas',
                'ordering': ['nombre'],
            },
        ),
        migrations.CreateModel(
            name='Vehiculo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(max_length=100, unique=True)),
                ('nombre', models.CharField(max_length=120)),
                ('emoji', models.CharField(default='🏍️', max_length=10)),
                ('categoria', models.CharField(default='Supersport', max_length=100)),
                ('clase', models.CharField(choices=[('Moto', 'Moto'), ('Offroad', 'Offroad')], default='Moto', max_length=20)),
                ('descripcion', models.TextField()),
                ('velocidad', models.PositiveSmallIntegerField(default=80)),
                ('aceleracion', models.PositiveSmallIntegerField(default=80)),
                ('manejo', models.PositiveSmallIntegerField(default=75)),
                ('frenado', models.PositiveSmallIntegerField(default=70)),
                ('velocidad_kmh', models.CharField(default='180', max_length=20)),
                ('traccion', models.CharField(default='RWD', max_length=30)),
                ('asientos', models.PositiveSmallIntegerField(default=1)),
                ('personalizable', models.BooleanField(default=True)),
                ('disponible_en', models.CharField(default='Southern San Andreas Super Autos', max_length=120)),
                ('precio', models.CharField(max_length=30)),
                ('precio_descuento', models.BooleanField(default=False)),
                ('precio_normal', models.CharField(blank=True, max_length=30)),
                ('descuento', models.PositiveSmallIntegerField(default=0)),
                ('ranking', models.PositiveIntegerField(default=10)),
                ('en_preventa', models.BooleanField(default=False)),
                ('creado_en', models.DateTimeField(auto_now_add=True)),
                ('actualizado_en', models.DateTimeField(auto_now=True)),
                ('marca', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='vehiculos', to='R3t4n.marca')),
            ],
            options={
                'verbose_name': 'Vehículo',
                'verbose_name_plural': 'Vehículos',
                'ordering': ['ranking', 'nombre'],
            },
        ),
    ]
