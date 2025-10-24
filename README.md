# Helpers to extract EFI Data from ROM Images
I tried to extract the EFI Option ROM of my graphics card rom to get its sha256 hash. I wanted to add the hash to my secureboot db to allow the option rom to load.
This was unessesarily complicated within Linux, so I wrote/updated some helpers to do this.

## extract_efi.py
A Python script to extract (compressed) EFI data from ROM images. The script is based on [GOPUpd.py](https://github.com/n0bra1n3r/gpu-passthrough-for-clevo-p650hp6/blob/master/roms/GOPUpd/GOPupd.py).
With all the 3000 Lines of code removed that I did not need. 

### Usage
```bash
python extract_efi.py <rom_file>
```

### Requirements
- Python 3.x

## UEFIRomExtract
Written in C to extract compressed efi data. This is a "fork" of [UEFIRomExtract](https://github.com/andyvand/UEFIRomExtract) by Andy Vandijck, which is only available for macOS. 
Based on 2 of the original source files I build a [Linux Version in my own repo](https://github.com/ccharon/UEFIRomExtract).

### Usage
```bash
UEFIRomExtract <compressed_efi_file> <output_file> 
```

## now its possible to extract the efi data from a rom image
```bash
~/romdir ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
❯ ./extract_efi.py nvidia.rom 
Wrote nvidia1.efi (offset 0xFC00, size 85504 bytes)

~/romdir ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
❯ ./UEFIRomExtract nvidia1.efi nvidia1_decompressed.efi
Found compressed EFI ROM start at 0x50
Input size: 85424, Output size: 164144, Scratch size: 13376

~/romdir ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
❯ pesign -h -i nvidia1_decompressed.efi 
0a59ecea83664aafdba00e26b87e9a6b5e4e50a5d68e63582f10f982958d6767 nvidia1_decompressed.efi

~/romdir ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
❯ sbverify --list nvidia1_decompressed.efi  
signature 1
image signature issuers:
 - /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation UEFI CA 2011
image signature certificates:
 - subject: /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Windows UEFI Driver Publisher
   issuer:  /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation UEFI CA 2011

```

0a59ecea83664aafdba00e26b87e9a6b5e4e50a5d68e63582f10f982958d6767 is the actual hash of the decompressed efi data, which can be added to the secureboot db. Yes I know I could have obtained it from tpm2 output, but where is the fun in that!?

