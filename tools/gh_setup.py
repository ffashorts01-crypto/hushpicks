#!/usr/bin/env python3
"""Push this repo to an EMPTY private GitHub repo and set the Actions secrets.
Usage: GH_TOKEN=<fine-grained token> python3 tools/gh_setup.py <owner>/<repo>
Needs env DASHSCOPE_API_KEY, CLOUDFLARE_API_TOKEN (and optionally CLOUDFLARE_ACCOUNT_ID, default below). Never prints secret values.
Token permissions on that single repo: Contents RW, Secrets RW, Workflows RW, Actions RW, Metadata R."""
import os, sys, json, base64, subprocess, urllib.request
from nacl import encoding, public
repo = sys.argv[1]; tok = os.environ['GH_TOKEN']
ACC = os.environ.get('CLOUDFLARE_ACCOUNT_ID', 'c8acd4ec6b566fc03896b8a8efb8b1f4')
def api(method, path, body=None):
    req = urllib.request.Request('https://api.github.com' + path, method=method, data=json.dumps(body).encode() if body is not None else None,
        headers={'Authorization': 'Bearer ' + tok, 'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as r: return json.loads(r.read() or '{}')
key = api('GET', f'/repos/{repo}/actions/secrets/public-key')
def seal(v): return base64.b64encode(public.SealedBox(public.PublicKey(key['key'].encode(), encoding.Base64Encoder())).encrypt(v.encode())).decode()
for name, val in [('DASHSCOPE_API_KEY', os.environ['DASHSCOPE_API_KEY']), ('CLOUDFLARE_API_TOKEN', os.environ['CLOUDFLARE_API_TOKEN']), ('CLOUDFLARE_ACCOUNT_ID', ACC)]:
    api('PUT', f'/repos/{repo}/actions/secrets/{name}', {'encrypted_value': seal(val), 'key_id': key['key_id']}); print('secret set:', name)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hdr = 'Authorization: Basic ' + base64.b64encode(f'x-access-token:{tok}'.encode()).decode()
subprocess.run(['git', '-c', 'http.extraheader=' + hdr, 'push', f'https://github.com/{repo}.git', 'HEAD:refs/heads/main'], cwd=root, check=True)
print('pushed to', repo)
