import uuid
from django.db import migrations, models


def assign_ids(apps, schema_editor):
    homes = apps.get_model('elonlar', 'Uy').objects.using(schema_editor.connection.alias)
    for pk in list(homes.filter(public_id=None).values_list('pk', flat=True)):
        homes.filter(pk=pk).update(public_id=uuid.uuid4())


class Migration(migrations.Migration):
    dependencies = [('elonlar', '0003_uy_egasi_uy_tasdiqlangan')]
    operations = [
        migrations.AddField('uy', 'public_id', models.UUIDField(null=True)),
        migrations.RunPython(assign_ids, migrations.RunPython.noop),
        migrations.AlterField('uy', 'public_id', models.UUIDField(default=uuid.uuid4, unique=True, editable=False)),
    ]
