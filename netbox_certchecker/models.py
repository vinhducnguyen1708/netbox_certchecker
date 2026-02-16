from django.contrib.postgres.fields import ArrayField
from django.db import models
from netbox.models import NetBoxModel
from taggit.managers import TaggableManager
from tenancy.models import Tenant, TenantGroup
from django.urls import reverse
from datetime import datetime
from zoneinfo import ZoneInfo
from OpenSSL import crypto
from django.utils import timezone
import os

class Certificate(NetBoxModel):
    name = models.CharField(
        max_length=254,
        help_text='Certificate name.'
    )
    url = models.URLField(
        max_length=1024,
        help_text='Certificate and associated URL. Use the check tool to periodically access HTTPS and check the expiration date of the certificate.'
    )
    comments = models.TextField(
        blank=True
    )
    device = models.ManyToManyField(
        to='dcim.Device',
        blank=True,
        verbose_name='Device',
        help_text='Device with certificate installed'
    )

    cert = models.FileField(
        upload_to='certchecker/%Y/%m/%d/',
        verbose_name='Certificate_file',
        help_text='You can upload your certificate file. This file is not used for monitoring.'
    )

    alert = models.BooleanField(
        default=True,
        help_text='Controls enable/disable of alerts. It can also be used to temporarily stop alerts.'
    )

    tags = TaggableManager(
        through='extras.TaggedItem',
        blank=True
    )
    
    tenant_group = models.ForeignKey(
        to=TenantGroup,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='certchecker_certificates',
        help_text='Tenant group for this certificate.'
    )

    tenant = models.ForeignKey(
        to=Tenant,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='certchecker_certificates',
        help_text='Tenant owning this certificate.'
    )

    not_after = models.DateTimeField(null=True, blank=True)
    
    def _update_not_after_from_cert(self):
        if not self.cert:
            self.not_after = None
            return

        cert_file_path = self.cert.path

        if not os.path.exists(cert_file_path):
            self.not_after = None
            return

        with open(cert_file_path, "rb") as f:
            x509 = crypto.load_certificate(crypto.FILETYPE_PEM, f.read())

        dt = datetime.strptime(
            x509.get_notAfter().decode("utf-8"),
            "%Y%m%d%H%M%SZ"
        )

        self.not_after = dt.replace(tzinfo=ZoneInfo("UTC"))

    def save(self, *args, **kwargs):
        """
        Lần save đầu để Django lưu record + file cert,
        sau đó đọc file để cập nhật not_after và save lại field này.
        """
        # Lưu lần 1: để file cert có mặt trên disk, có .path thật
        super().save(*args, **kwargs)

        # Cập nhật not_after từ file cert
        self._update_not_after_from_cert()

        # Lưu lần 2: chỉ update field not_after vào DB
        super().save(update_fields=['not_after'])

    def get_absolute_url(self):
        return reverse('plugins:netbox_certchecker:certificate', args=[self.pk])

    class Meta:
        ordering = ('name',)

    def __str__(self):
        return self.name

    def delete(self, *args, **kwargs):

        super().delete(*args, **kwargs)

        # Delete file from disk
        self.cert.delete(save=False)

