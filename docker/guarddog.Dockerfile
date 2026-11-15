# Independent evaluation baseline; never build or install a package under review.
# Verify the separate upstream checkout is clean at this exact revision first:
# git -C /path/to/guarddog rev-parse HEAD
# e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f
# From the evaluation repository:
# docker build --build-context guarddog_src=/path/to/guarddog \
#   -f docker/guarddog.Dockerfile -t npm-pr-guarddog:local .
# Inspect the resulting image ID and record it; a tag is never a study pin.
FROM python:3.10-slim-bullseye@sha256:f1fb49e4d5501ac93d0ca519fb7ee6250842245aba8612926a46a0832a1ed089
LABEL org.opencontainers.image.source="https://github.com/DataDog/guarddog"
LABEL research.upstream.revision="e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f"
RUN addgroup --system --gid 1000 guarddog \
    && adduser --system --shell /bin/bash --uid 1000 --ingroup guarddog guarddog
WORKDIR /app
COPY --from=guarddog_src / /app
COPY docker/guarddog-constraints.txt /tmp/guarddog-constraints.txt
# Use unchanged upstream code. Constraints pin captured runtime dependencies;
# retain the image ID and pip freeze because build tooling/platform may differ.
RUN pip install --no-cache-dir --constraint /tmp/guarddog-constraints.txt .
USER guarddog
ENTRYPOINT ["guarddog"]
