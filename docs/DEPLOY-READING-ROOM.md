# Deploy the reading rooms to Cloudflare

## Public excerpt edition

The separate `maso-archive-reading-room-excerpt` Worker serves the public
edition at the root of its workers.dev address. It reads from the R2 bucket
of the same name. The build uses the shared frontend, catalog and restoration
data. Each excerpt contains up to three body paragraphs and 1,000 Unicode
characters including paragraph breaks. A short article can fit within those
limits. Records without eligible prose remain in the catalog. The public volume
list uses metadata-stripped JPEG thumbnails up to 160 × 224 pixels, made from
the reader's verified cover derivatives. Volumes without a cover use a
placeholder. Each cover tile opens the volume. The December 2, 2026 build has
5,030 excerpts, 29 metadata-only records and 145 distinct thumbnails shared by
173 catalog entries. [Public excerpt reading room](https://maso-archive-reading-room-excerpt.iolo.workers.dev/)

Use the project Python dependencies in `requirements.txt` (including Pillow)
and install the frontend dependencies with `npm ci` in `web/`. Build into a
fresh directory. Set `VOLUNTEER_OUTPUT` to the verified full
reader directory whose catalog you want to use.

```sh
make build-excerpt-reading-room PYTHON=.venv/bin/python \
  VOLUNTEER_OUTPUT=dist/reading-room-volunteer-20261202 \
  EXCERPT_OUTPUT=dist/reading-room-excerpt-release
```

Load the four deployment variables described below from the ignored
`tools/reading_room/.deploy/credentials.env`. They must grant Worker deployment
access in the target account and object read/write access to the excerpt
bucket. Run the public deployer against that same build.
It checks the excerpt inventory, verifies R2 uploads and publishes a Worker
that serves the exact file list for that release. The public URL requires
no share token.

```sh
. tools/reading_room/.deploy/credentials.env
.venv/bin/python -m tools.reading_room.deploy_excerpts --output dist/reading-room-excerpt-release --apply
```

## Volunteer edition

Storage: [what to preserve and where new work belongs](STORAGE.md). Historical paths remain available through compatibility links.

This deploys the existing static export to the resources you prepared:

- R2 bucket: `maso-archive-reading-room-volunteer`
- Worker: `maso-archive-reading-room-volunteer`
- Address: `https://maso-archive-reading-room-volunteer.iolo.workers.dev`

The share URL will be `https://maso-archive-reading-room-volunteer.iolo.workers.dev/<random-token>/#/review`.
Anyone with that link can read the collection; there are no accounts or passwords.
The app remains static, with no application backend. The Worker only checks the
URL token and streams exported static files from R2, including JSON, build-time
images, text and ordinary software attachments. It performs no page rendering,
image transformation or restoration. Review notes still live in each volunteer's
browser and are exported manually as JSON. The reading room is a sample consumer
of the archive, not an archive preservation output.

Current publication policy excludes `raw-ocr.zip`: the UI does not offer it,
the uploader omits it, and the Worker returns 404 for its direct URL without
querying R2. Previously uploaded OCR ZIP objects need not be deleted for this
rule to take effect after Worker deployment. Local validation stages can retain
the complete native package inventory; archival source packages are unchanged.

The post-migration policy is physical removal: after all archive migrations,
no `raw-ocr.zip` remains in the archive, reader builds or R2, and builds no longer
produce it. A reviewed exact-key cleanup will remove the old R2 objects and
verify absence; the transitional Worker filename block can then be removed.
Keep the upload exclusion. This final cleanup is **not to run now**; unique OCR
evidence must first be preserved in the migrated archive representation.

The December 8, 2026 volunteer release published the paper listing index and rotated the share link. Retrieve the current link with the private `--show-link` command below. [December 8 deployment receipt](../metadata/catalog/reading-room-cloudflare-2026-12-08.json)

The December 2, 2026 volunteer deployment retained the share link and verified
all 413,483 publishable files. [December 2 deployment receipt](../metadata/catalog/reading-room-cloudflare-2026-12-02.json)

The November 25, 2026 deployment contained **5,059 article records**, including
3,386 CD records, 784 PDF records and 889 JPEG records from 23 scanned volumes.
January 1987 contributes 41 articles, including 붓한자루 on page 69. [Deployment receipt](../metadata/catalog/reading-room-cloudflare-2026-11-25.json)

The November 8, 2026 deployment contained all 21 completed PDF passes and all
three CDs: 4,170 records (784 PDF and 3,386 CD). March and July 1995 are included.
The upload verified 42,472 changed files and reused 232,143 unchanged files;
no remote objects were deleted. The deployment receipt is
`metadata/catalog/reading-room-cloudflare-2026-11-08.json`.
Live checks matched 23 deployed resources, including both new issue documents,
text/listing downloads, OCR ZIPs and scan crops. HEAD and range requests passed;
missing and incorrect tokens returned 404.

## One-time preparation

Use Python 3.10+ for deployment. Node.js is only needed to rebuild the frontend
or run the Worker tests. There is no Wrangler or AWS CLI dependency.

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/reading_room/requirements-deploy.txt
```

If `.venv` already exists, reuse it and run only the install command.

In the R2 bucket's **Settings**, leave the **Public Development URL** disabled
and do not attach a public custom domain. The Worker accesses the bucket through
its binding; enabling a separate public endpoint would bypass the share link.
No R2 CORS configuration is needed: every browser request uses the Worker origin.
The script does not change bucket public-access settings.

Prepare these credentials:

| Environment variable | Where to get it / permissions |
| --- | --- |
| `CLOUDFLARE_ACCOUNT_ID` | Your 32-character account ID from the Cloudflare dashboard. |
| `CLOUDFLARE_API_TOKEN` | An API token with **Account → Workers Scripts → Edit**, limited to the account containing this Worker. The API documentation calls this permission `Workers Scripts Write`. |
| `R2_ACCESS_KEY_ID` | The S3 Access Key ID from an R2 API token with **Object Read & Write**, restricted to `maso-archive-reading-room-volunteer`. |
| `R2_SECRET_ACCESS_KEY` | The matching S3 Secret Access Key, shown when the R2 token is created. |

These are two different credential sets. The account API token deploys the
Worker; the R2 S3 key pair uploads objects. Do not use your global account API
key. This script assumes the bucket is in R2's default jurisdiction, whose S3
endpoint is `<account-id>.r2.cloudflarestorage.com`.
See [R2 authentication](https://developers.cloudflare.com/r2/api/tokens/) and the
[Worker upload API](https://developers.cloudflare.com/api/resources/workers/subresources/scripts/methods/update/).

Store deployment credentials and share-link state in `tools/reading_room/.deploy/`,
beside the Python deployer. Git ignores the entire directory, including pending
and previous tokens. From the repository root, prepare the local file.

```sh
(umask 077 && mkdir -p tools/reading_room/.deploy && touch tools/reading_room/.deploy/credentials.env)
chmod 700 tools/reading_room/.deploy
chmod 600 tools/reading_room/.deploy/credentials.env
```

Edit that file in your editor, replacing these placeholders:

```sh
export CLOUDFLARE_ACCOUNT_ID='your-account-id'
export CLOUDFLARE_API_TOKEN='your-workers-api-token'
export R2_ACCESS_KEY_ID='your-r2-access-key-id'
export R2_SECRET_ACCESS_KEY='your-r2-secret-access-key'
```

Load it into the current terminal:

```sh
. tools/reading_room/.deploy/credentials.env
```

Credentials are never sent to visitors,
embedded in the frontend, or stored as Worker bindings. Only the independently
generated **share token** is installed as a Worker secret. Do not paste API keys
into chat, commit them, or run the deployment with shell tracing (`set -x`).

## Validate and deploy

Use the directory containing the verified **data export and frontend**. For the
prepared December 8 volunteer release, set this shell variable from the repository root:

```sh
reader=dist/reading-room-volunteer
```

To rebuild from archive inputs, use a fresh directory for both commands below.
The first command builds the combined CD, PDF and JPEG catalog. The second
exports the reviewed logical lines, adds the paper listing index to the data
manifest and compiles the frontend against that index.

```sh
reader=dist/reading-room-volunteer-rebuild
make export-all-volunteer-reading-room PYTHON=.venv/bin/python VOLUNTEER_OUTPUT="$reader"
make build-volunteer-reading-room VOLUNTEER_OUTPUT="$reader" VOLUNTEER_BASE=./
```

Run the local dry run first. It needs neither credentials nor boto3:

```sh
python3 tools/reading_room/deploy_cloudflare.py --output "$reader"
```

It validates every staged data file against `data/manifest.json`, excludes OCR
ZIPs from the upload inventory, verifies that the entry page uses relative asset
URLs, and prints the upload size and file count. It makes no
network requests, uploads nothing, and creates no secret. For the December 8
release the preflight should report **5,059 articles, including 889 JPEG
articles from 23 volumes**. It checks the selection and per-volume article
counts before the full local hash pass.

Then publish:

```sh
.venv/bin/python tools/reading_room/deploy_cloudflare.py --output "$reader" --apply
```

To deploy the full current reader and replace the share URL in one operation:

```sh
.venv/bin/python tools/reading_room/deploy_cloudflare.py \
  --output "$reader" --apply --rotate-link --jobs 128
```

Token rotation takes effect after upload when the Worker is published. Existing
share links then stop working. Ordinary deployment logs omit the token; obtain
the new link with `--show-link` after live checks pass.

This command:

1. Validates the export and authenticates against both services.
2. Uploads manifest-listed data and `assets/` under the bucket's `site/` prefix.
   Unlisted files elsewhere in the output directory are not uploaded.
3. Skips objects with matching SHA-256 metadata, size, content type, and cache
   policy. New uploads carry an MD5 integrity check and are checked afterward.
4. Uploads `data/manifest.json` and `index.html` after all other files succeed.
5. Replaces the named Worker's code and bindings with this static delivery
   Worker, its `ARCHIVE` R2 binding, and its `SHARE_TOKEN` secret. It disables
   Worker observability, enables the existing workers.dev endpoint, and disables
   preview URLs. It does not create a bucket, register a domain, or delete objects.
6. Checks the hosted entry page, catalog, scan volume documents and scan page indexes against local hashes, checks response
   headers, and verifies that an unlisted data URL returns 404.

The initial upload may take a while because the collection has many small files.
The default is eight upload threads; use `--jobs 4` for a slower connection.
Large updates can use up to 128 concurrent threads while retaining the same
per-file hash, MD5, metadata and post-upload checks. Progress includes transferred
bytes and prints at approximately 30-second intervals between completed batches.
Lower `--jobs` if the connection or service becomes overloaded; SDK retries remain
enabled. See [R2 limits](https://developers.cloudflare.com/r2/platform/limits/) and
[capacity troubleshooting](https://developers.cloudflare.com/r2/platform/troubleshooting/).
Do not rebuild the export or run a second deployment while it is uploading.

The script intentionally owns this dedicated Worker's code and bindings. Any
existing placeholder implementation or unrelated bindings will be replaced.
The Worker source is [cloudflare-worker.mjs](../tools/reading_room/cloudflare-worker.mjs).

After a successful deployment, obtain the link:

```sh
.venv/bin/python tools/reading_room/deploy_cloudflare.py --show-link
```

This prints the real share URL. It is omitted from normal deployment logs.
The random token is stored with mode `0600` in
`tools/reading_room/.deploy/share-token` and is reused on later deployments.
For recovery or deployment from another machine, back up the credentials and
current token privately. Keeping the same token preserves existing volunteer links.
When restoring a backup from before the November 26 cleanup, recover
`credentials.env` and `share-token` from its
`archive/operations/reading-room-deploy/` directory into the new location
before publishing. If the backup contains a pending token, follow the
interrupted-publication procedure below.

The bare Worker address returning **404 is expected**. Open the complete share
link, including the token and the slash before `#/review`.

## Updates, recovery, and changing the link

For frontend changes, rebuild the frontend in the selected directory and run
`--apply` against it again. For new restorations, follow both rebuild commands
and the dry run above, then publish from that same directory. A successful
upload of an earlier export can still leave the new volumes absent. To check the
November 25 release in the browser, open `#/issues/maso-1987-12` under the
existing share link and look for its 37 articles.

The upload is resumable: rerun the same command after an interruption. Files
already uploaded and verified are skipped. SDK retries handle transient R2
errors. Objects are updated **in place**, so an update is not an atomic release;
readers may see a mixture of old and new data during an upload. Run data updates
between volunteer review sessions. Upload failures stop before publishing the
new manifest, entry page, or Worker. There is no automatic rollback or deletion
of obsolete objects; files removed from a later export remain stored until you
remove them separately.

To update only the Worker code, or to rotate the secret link without uploading
the collection again:

```sh
# Worker update; retain the share URL.
.venv/bin/python tools/reading_room/deploy_cloudflare.py --output "$reader" --apply --worker-only

# Replace the share URL; old links will stop working once the Worker is deployed.
.venv/bin/python tools/reading_room/deploy_cloudflare.py --output "$reader" --apply --worker-only --rotate-link
.venv/bin/python tools/reading_room/deploy_cloudflare.py --show-link
```

`--worker-only` requires the local entry page and export manifest to match the
previously uploaded versions. Use a full deployment if they differ. Link changes
do not change the browser origin, so saved review notes remain available in the
same browser. Downloaded files and notes are not revoked.

If Worker publication is interrupted, `share-token.pending` preserves the token
that may have reached Cloudflare. The next deployment stops rather than silently
generating another link. Recover by adopting that token and redeploying:

```sh
# First preserve the previous token if the share-token file exists:
cp tools/reading_room/.deploy/share-token tools/reading_room/.deploy/share-token.previous
# If this was the first deployment, skip the cp command above.
mv tools/reading_room/.deploy/share-token.pending tools/reading_room/.deploy/share-token
.venv/bin/python tools/reading_room/deploy_cloudflare.py --output "$reader" --apply --worker-only
```

The retry publishes the saved token consistently. If publication succeeded but
live verification failed, there may already be a working deployment; retry
`--apply --worker-only` after checking the Worker binding and credentials.

For 401/403 API errors, check the account ID and token scopes. A failed or
interrupted upload does not require clearing the bucket. No deployment can
complete until all files match the local manifest.

## Sharing behavior and cost

The Worker returns 404 for a missing or incorrect token, offers no directory
listing, accepts only GET/HEAD for files, and supports conditional and ranged
downloads. It sends `noindex`, `no-referrer`, and `private, no-store` headers.
There is no shared CDN cache that could continue serving files after link
rotation. Link recipients can still copy or forward the link. Robots directives
discourage indexing; they are not access controls.

Storage and request charges depend on the stored collection, retained older
objects and usage. Each upload run checks remote metadata; new objects add
write and verification requests. Check current limits and rates in
[R2 pricing](https://developers.cloudflare.com/r2/pricing/).

The Workers free plan allows 100,000 requests per day. Each asset/data fetch
counts, not just each visitor; exceeding the daily free limit can interrupt
access. This Worker usually makes one R2 HEAD and one GET per file request.
See [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/).

## Local verification

```sh
python3 -m unittest discover -s tests -p test_reading_room_deploy.py
node tools/reading_room/cloudflare-worker.test.mjs
python3 tools/reading_room/deploy_cloudflare.py
```

Tests exercise resumable uploads, failed-upload ordering, credential handling,
path restrictions, MIME types, Unicode paths, conditional requests, ranges,
token checks, and storage failures. They use local fakes; they do not deploy or
require an account. Live verification runs automatically after `--apply`.
Live checks send an explicit deployment-client User-Agent and retry transient
transfer timeouts; they do not expose the secret URL in normal logs.

Implementation references:
[R2 with boto3](https://developers.cloudflare.com/r2/examples/aws/boto3/),
[Worker multipart upload metadata](https://developers.cloudflare.com/workers/configuration/multipart-upload-metadata/),
[R2 Worker API](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/).
