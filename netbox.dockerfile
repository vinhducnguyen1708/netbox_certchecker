FROM netboxcommunity/netbox:v4.4-3.4.0

USER root
COPY dist/netbox_certchecker-1.0.tar.gz /tmp/
RUN /usr/local/bin/uv pip install /tmp/netbox_certchecker-1.0.tar.gz && \
    /usr/local/bin/uv pip install pyopenssl

USER unit
