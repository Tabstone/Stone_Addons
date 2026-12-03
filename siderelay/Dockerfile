ARG BUILD_FROM
FROM ${BUILD_FROM}

USER root

ENV SIDERELAY_WEB_PORT=18785 \
    SIDERELAY_DATA_DIR=/config/data \
    SIDERELAY_SECRETS_DIR=/config/secrets \
    SIDERELAY_IPA_INBOX_DIR=/config/data/IPA-Inbox \
    HOME=/config/data

COPY rootfs /
COPY run.sh /run.sh

RUN chmod 755 /run.sh /etc/cont-init.d/20-folders.sh /etc/cont-init.d/99-run.sh

EXPOSE 18785

ENTRYPOINT ["/run.sh"]
