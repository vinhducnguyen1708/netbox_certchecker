from rest_framework import serializers

from netbox.api.serializers import NetBoxModelSerializer
from tenancy.api.serializers import TenantSerializer, TenantGroupSerializer
from ..models import Certificate
from django.conf import settings
from OpenSSL import crypto
import os, datetime

class CertificateSerializer(NetBoxModelSerializer):
    expired_date = serializers.SerializerMethodField()
    tenant_group = TenantGroupSerializer(required=False, allow_null=True)
    tenant = TenantSerializer(required=False, allow_null=True)
    class Meta:
        model = Certificate
        fields = (
            'id', 'name', 'url', 'cert', 'device', 'alert',
            'comments', 'tags', 'custom_fields',
            'created', 'last_updated', 'expired_date', 'tenant_group', 'tenant'
        )

    def get_expired_date(self, obj):
        try:
            cert_file_path = os.path.join(settings.MEDIA_ROOT, str(obj.cert))
            with open(cert_file_path, "rb") as f:
                x509 = crypto.load_certificate(crypto.FILETYPE_PEM, f.read())
            not_after = datetime.datetime.strptime(
                x509.get_notAfter().decode("utf-8"), "%Y%m%d%H%M%SZ"
            )
            return not_after.isoformat()
        except Exception:
            return None


