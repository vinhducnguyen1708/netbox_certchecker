import os
from datetime import datetime, timedelta

import django_tables2 as tables
from django.utils.translation import gettext as _
from django.utils.html import format_html
from django.utils import timezone
from django.conf import settings

from netbox.tables import NetBoxTable, columns
from .models import Certificate
from OpenSSL import crypto

class CertificateTable(NetBoxTable):
    name = tables.Column(linkify=True)

    device = columns.ManyToManyColumn(
        verbose_name=_('Device'),
        linkify_item=('dcim:device', {'pk': tables.A('pk')})
    )

    expired_date = tables.Column(verbose_name="Expired Date", empty_values=(), order_by=('not_after',))

    status = tables.Column(
        verbose_name="Status",
        empty_values=(),
        order_by=('not_after',)
    )

        
    def render_expired_date(self, record):
        if not record.not_after:
            return "N/A"
        return timezone.localtime(record.not_after).strftime("%Y-%m-%d %H:%M:%S")

    def render_status(self, record):
        not_after = record.not_after
        if not not_after:
            return format_html('<span style="color:gray; font-size:18px;">?</span>')

        now = timezone.now()
        warning_threshold = now + timedelta(days=30)

        if not_after <= now:
            return format_html('<span style="color:red; font-size:18px;">&#10060;</span>')
        elif not_after <= warning_threshold:
            return format_html('<span style="color:orange; font-size:20px;">&#9888;</span>')
        else:
            return format_html('<span style="color:green; font-size:20px;">&#10004;</span>')

    class Meta(NetBoxTable.Meta):
        model = Certificate
        fields = (
            'pk', 'id', 'name', 'cert', 'url', 'alert',
            'comments', 'device', 'actions', 'expired_date', 'tenant_group', 'tenant', 'tags'
        )
        default_columns = ('name', 'url', 'cert', 'alert', 'expired_date')
