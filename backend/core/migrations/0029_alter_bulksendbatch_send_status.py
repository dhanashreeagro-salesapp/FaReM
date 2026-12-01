from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0028_populate_user_reporting_hierarchy'),
    ]

    operations = [
        migrations.AlterField(
            model_name='bulksendbatch',
            name='send_status',
            field=models.CharField(
                choices=[
                    ('Pending', 'Pending'),
                    ('InProgress', 'In Progress'),
                    ('Completed', 'Completed'),
                    ('Failed', 'Failed'),
                ],
                default='Pending',
                max_length=20,
            ),
        ),
    ]
