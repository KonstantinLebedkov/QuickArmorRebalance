"""Build the installable ZIP from a compiled QuickArmorRebalance.dll.

Run from anywhere: python release/build_package.py --dll PATH --output PATH
"""

import argparse
import base64
import json
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parent.parent
RELEASE = ROOT / 'release'
NAME = 'Unofficial Update - Quick Armor Rebalance'
VERSION = '1.1.0'
DESCRIPTION = (
    'Unofficial update for Quick Armor Rebalance 1.6.9 on Skyrim 1.7.104. '
    'Rebuilds the SKSE plugin for the current runtime and fixes a startup '
    'trampoline allocation failure. Requires the original mod.'
)
DLL_PATH = 'SKSE/Plugins/QuickArmorRebalance.dll'


def make_files(dll: Path) -> dict[str, bytes]:
    banner = (RELEASE / 'banner.png').read_bytes()

    info = ET.Element('fomod')
    ET.SubElement(info, 'Name').text = NAME
    ET.SubElement(info, 'Version', MachineVersion=VERSION).text = VERSION
    ET.SubElement(info, 'Description').text = DESCRIPTION

    xsi = 'http://www.w3.org/2001/XMLSchema-instance'
    ET.register_namespace('xsi', xsi)
    config = ET.Element('config', {
        f'{{{xsi}}}noNamespaceSchemaLocation':
        'http://qconsulting.ca/fo3/ModConfig5.0.xsd'
    })
    ET.SubElement(config, 'moduleName').text = NAME
    ET.SubElement(config, 'moduleImage', path='fomod/header.png',
                  showImage='true', showFade='false', height='150')
    required = ET.SubElement(config, 'requiredInstallFiles')
    ET.SubElement(required, 'file', source=DLL_PATH, destination=DLL_PATH)

    values = [
        ('customFileName', NAME),
        ('logicalFileName', NAME),
        ('version', VERSION),
        ('category', 'Patches'),
        ('shortDescription', DESCRIPTION),
        ('description', DESCRIPTION),
        ('pictureUrl', 'data:image/png;base64,' + base64.b64encode(banner).decode('ascii')),
    ]
    override = [
        {'type': 'attribute', 'source': 'metadata.' + key, 'key': key, 'value': value}
        for key, value in values
    ]
    # Vortex's native FOMOD parser rejected an XML declaration in this package.
    # Keep both XML documents declaration-free, as in the validated release ZIP.
    return {
        DLL_PATH: dll.read_bytes(),
        'fomod/info.xml': ET.tostring(info, encoding='utf-8'),
        'fomod/ModuleConfig.xml': ET.tostring(config, encoding='utf-8'),
        'vortex_override_instructions.json': json.dumps(
            override, ensure_ascii=False, separators=(',', ':')).encode('utf-8'),
        'fomod/header.png': banner,
        'LICENSE-QuickArmorRebalance.txt': (ROOT / 'LICENSE').read_bytes(),
        'LICENSE-CommonLibSSE.txt': (RELEASE / 'LICENSE-CommonLibSSE.txt').read_bytes(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dll', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    files = make_files(args.dll)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, content in files.items():
            archive.writestr(path, content)
    with zipfile.ZipFile(args.output) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == set(files)
        assert ET.fromstring(archive.read('fomod/info.xml')).findtext('Name') == NAME
        assert ET.fromstring(archive.read('fomod/ModuleConfig.xml')).findtext('moduleName') == NAME
    print(args.output)


if __name__ == '__main__':
    main()
