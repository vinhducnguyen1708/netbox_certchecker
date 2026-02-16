from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    dependencies = [
        ('netbox_certchecker', '0001_initial'),
        ('tenancy', '0001_initial'),  
    ]

    operations = [
        migrations.AddField(
            model_name='certificate',
            name='tenant_group',
            field=models.ForeignKey(
                to='tenancy.tenantgroup',
                on_delete=django.db.models.deletion.SET_NULL,
                blank=True,
                null=True,
                related_name='certchecker_certificates',
            ),
        ),
        migrations.AddField(
            model_name='certificate',
            name='tenant',
            field=models.ForeignKey(
                to='tenancy.tenant',
                on_delete=django.db.models.deletion.SET_NULL,
                blank=True,
                null=True,
                related_name='certchecker_certificates',
            ),
        ),
    ]