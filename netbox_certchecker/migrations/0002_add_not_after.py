from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_certchecker', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='certificate',
            name='not_after',
            field=models.DateTimeField(null=True, blank=True),
        ),
    ]
