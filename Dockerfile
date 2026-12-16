# ogbon.com: the static site served by nginx on 127.0.0.1:8092 (nginx.conf). Built and pushed to
# ghcr.io/ogbonhq/ogbon-website:<branch> by CI; the web VM pulls :main (deploy/ogbon-web-update.sh).
# Docker Hub's nginx image through Google's mirror (same digest); CI could not pull from Docker Hub on 2026-12-16.
FROM mirror.gcr.io/library/nginx:1.30.6-alpine

RUN rm -f /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/nginx.conf

WORKDIR /usr/share/nginx/html
RUN rm -f index.html 50x.html
COPY index.html vulnerability-discovery.html agent-protection.html ogbon-os.html demo.html pricing.html report.html incident.html about.html blog.html compare.html \
     privacy.html terms.html 404.html \
     styles.css script.js sound.js \
     favicon.ico favicon.svg apple-touch-icon.png site.webmanifest robots.txt llms.txt llms-full.txt 3627f39df03973e833f8d6dbe655a696.txt sitemap.xml ./
COPY assets/ assets/
COPY blog/ blog/
COPY compare/ compare/
COPY docs/ docs/

# Not served: the updater copies these out of the image onto the VM.
COPY deploy/ /opt/ogbon-web/deploy/

ARG GIT_SHA=unknown
LABEL org.opencontainers.image.revision=$GIT_SHA
ENV NGINX_ENTRYPOINT_QUIET_LOGS=1
HEALTHCHECK --interval=10s --timeout=3s --start-period=10s --start-interval=1s --retries=3 \
  CMD wget -q -O /dev/null http://127.0.0.1:8092/ || exit 1
