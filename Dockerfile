FROM odoo:18.0

USER root
RUN apt-get update && apt-get install -y \
    nano \
    wkhtmltopdf \
    && rm -rf /var/lib/apt/lists/*

RUN chown -R odoo:odoo /var/lib/odoo /mnt/extra-addons

USER odoo

COPY ./custom_addons /mnt/extra-addons

ENV ADDONS_PATH="/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons"

EXPOSE 8069

CMD ["odoo", "-c", "/etc/odoo/odoo.conf"]
