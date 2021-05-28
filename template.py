#!/usr/bin/env python3
import sys
import os
import pprint
import json

def main():
    print('Environment: {}'.format(json.dumps(dict(**os.environ), indent=4, sort_keys=True)))
    print('TEMPLATEJSON: {}'.format(json.dumps(json.load(os.environ.get('TEMPLATEJSON')), indent=4, sort_keys=True)))

if __name__ == '__main__':
    sys.exit(main())
