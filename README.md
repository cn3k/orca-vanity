# orca vanity

![orca](preview/orca.png)
`qhwzz3nqkwmrc7fz...` is not an address you'll ever remember. sometimes you
just want one that starts with your handle, so this tiny python script
brute-forces ed25519 keypairs until the resulting onion address starts with
whatever prefix you give it.

## Usage
```
git clone https://github.com/cn3k/orca-vanity.git
cd orca-vanity
pip install cryptography
py main.py example
```

## Example
```
~/Projects/orca-vanity > python main.py example
[*] orca-vanity started
[+] target prefix: example
[*] status: 1,564,000 keys generated, no match yet^C
[-] aborted by user after 1,564,343 attempts

~/Projects/orca-vanity > python main.py asd
[*] orca-vanity started
[+] target prefix: asd
[*] status: 90,000 keys generated, no match yet
[+] MATCH FOUND after 90,778 attempts
[+] onion address: asd6vwvcz4ejix7nhtu2mdg3sesdaq5ijwbm4qiahfcz5en36ne6qead.onion
[+] private key saved: asd.onion.key
[!] never share or transmit the private key file
```
## License
[MIT](LICENSE)
