# mihomo-oci-label

A small Python/Pillow script that renders a single annotated PNG answering one question:
**where does a given OCI image label come from, and what is its exact file?**

The reference case is `metacubex/mihomo:latest`, whose
`org.opencontainers.image.description` label contains a sentence unrelated to the kernel.

## What the image shows

Left panel — provenance:

- `GET https://registry-1.docker.io/v2/metacubex/mihomo/manifests/latest`
  → `HTTP 200`, `docker-content-digest: sha256:4c2495d7…`
- `GET …/blobs/sha256/a63b6128…` → `307` to the CDN → `200`, 2,356 bytes,
  sha256 identical to the digest in the URL
- the local containerd blob path on the host

Right panel — the file itself, pretty-printed, with the label line highlighted
(byte offset 303, single-line JSON, no newlines).

## Run

```bash
pip install pillow
python3 render_v3.py        # -> mihomo-label.png (1600x740)
```

Fonts are resolved from `/system/fonts/DroidSansMono.ttf`; change `MONO` in the script
to use another monospace font.

## Rendered output

![rendered](mihomo-label.png)

## License

MIT
