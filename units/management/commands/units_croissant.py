import csv
import json
import hashlib
from pathlib import Path
import mlcroissant as mlc
from django.core.management.base import BaseCommand
from django.db import models
from units.models import Units


class Command(BaseCommand):
    help = "Exports data from a Django model to CSV and generates a Croissant metadata.json"

    def handle(self, *args, **options):
        output_dir = Path("croissant")
        output_dir.mkdir(exist_ok=True)
        csv_path = output_dir / "units.csv"
        jsonld_path = output_dir / "units.json"

        # 1. Export Django queryset to CSV
        model_fields = [
            f for f in Units._meta.fields if not isinstance(f, models.AutoField)
        ]
        field_names = [f.name for f in model_fields]

        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(field_names)
            for obj in Units.objects.all().iterator():
                writer.writerow([getattr(obj, name) for name in field_names])

        # 2. Compute SHA-256 checksum (required by Croissant)
        sha256_hash = hashlib.sha256(csv_path.read_bytes()).hexdigest()

        # 3. Define the FileObject
        distribution = [
            mlc.FileObject(
                id="units-csv",
                name="units.csv",
                content_url="units.csv",
                encoding_formats="text/csv",
                sha256=sha256_hash,
            )
        ]

        # 4. Map Django field types to Croissant/Schema.org data types
        croissant_fields = []
        for field in model_fields:
            croissant_fields.append(
                mlc.Field(
                    id=f"records/{field.name}",
                    name=field.name,
                    description=str(field.help_text or f"The {field.name} field"),
                    data_types=self._map_django_type(field),
                    source=mlc.Source(
                        file_object="units-csv",
                        extract=mlc.Extract(column=field.name),
                    ),
                )
            )

        # 5. Assemble RecordSet and Metadata
        record_sets = [
            mlc.RecordSet(
                id="records",
                name="records",
                description=f"Records exported from {Units.__name__}",
                fields=croissant_fields,
            )
        ]

        metadata = mlc.Metadata(
            name=f"{Units.__name__.lower()}-dataset",
            description="Dataset exported from Django models.",
            cite_as="@misc{django_export, title={Dataset Export}}",
            license=["https://creativecommons.org"],
            version="1.0.0",
            distribution=distribution,
            record_sets=record_sets,
        )

        # 6. Validate and write croissant.json
        with open(jsonld_path, "w", encoding="utf-8") as f:
            json.dump(metadata.to_json(), f, indent=4)

        self.stdout.write(self.style.SUCCESS(f"Created Croissant dataset at {jsonld_path}"))

    def _map_django_type(self, field):
        if isinstance(field, (models.IntegerField, models.BigIntegerField)):
            return mlc.DataType.INTEGER
        elif isinstance(field, (models.FloatField, models.DecimalField)):
            return mlc.DataType.FLOAT
        elif isinstance(field, models.BooleanField):
            return mlc.DataType.BOOL
        elif isinstance(field, (models.DateField, models.DateTimeField)):
            return mlc.DataType.DATE
        return mlc.DataType.TEXT
