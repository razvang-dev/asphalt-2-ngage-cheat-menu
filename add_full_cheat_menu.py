#!/usr/bin/env python3
"""
Asphalt: Urban GT 2 (Nokia N-Gage, preview 2.0.157) - Full cheat menu
by RazvanG - https://github.com/razvang-dev

Adds CHEATS to the pause menu, with all of the game's hidden cheats and debug options.
Needs Python 3.8 or newer and your own dump of the preview. Nothing else to install.

  python add_full_cheat_menu.py DUMP [-o OUTPUT.zip]

DUMP is a .zip or a folder. It is only read, never changed.
The retail game (2.0.194) cannot be patched. It has its own cheat code, see README.md.
"""
import argparse,hashlib,os,struct,sys,zipfile

APP='system/apps/6rbc/6rbc.app'
CLEAN='aa9c88194d1012aa3e0c50dc84cc6e5b87e472112f009cb620ad1603312b53b3'
RESULT='d363ef91c67cd83a47246fe3e465b9f49e717d1b1f6cb944a20cc7d1e28a0cf2'
RETAIL='ca16099be2d1e2292d5ab79a214f8bdaa3baef99d06ae880111464f16684eca6'
BASE=0x10000000;CODE=0x7c
# The preview needs cwp.dat, but Project ITERUM up to v0.51.1 takes this file alone
# for a broken ECP set and does not start the game. It gets another name.
MARKER='system/apps/6rbc/cwp.dat'
PATCHES=[  # address, original instruction, new instruction
    (0x100adea0, 0xeb007ed2, 0xeb02ce0e),  # pause menu: add CHEATS before Exit game
    (0x100ac4c0, 0xe5980304, 0xea02d43a),  # cheat menu: add the new entries
    (0x100eadd8, 0xe59c1164, 0xeb01da39),  # text for Freeze Opponents
    (0x1015a57c, 0x002e0070, 0x002e0078),  # E:cwp.dat is now E:cwx.dat, see MARKER
]
RESEARCH=[ # address, original instruction, instruction in RazvanG's earlier research copy
    (0x100adea0, 0xeb007ed2, 0xebfdd59a),  # CHEATS
    (0x10023510, 0xe92d4070, 0xe92d4007),  # CHEATS
    (0x10023514, 0xe1a06000, 0xeb02df44),  # CHEATS
    (0x10023518, 0xe3a00034, 0xe8bd4007),  # CHEATS
    (0x1002351c, 0xeb0110d0, 0xea02a933),  # CHEATS
    (0x10099538, 0x0a000048, 0xe1a00000),  # FPS
    (0x100a2a50, 0x0a000046, 0xe1a00000),  # AI errors
    (0x100a3468, 0x0a000021, 0xe1a00000),  # AI errors
]
NEW=bytes.fromhex('''
f0412de928d04de28f71fdeb0010a0e338e1fdeb0070a0e10040a0e3e0608fe20460d6e7ff0056e33100000a0e0056e30400
001a2d3ba0e3603083e2033097e7000053e32800000a08008de20810a0e10620a0e10030a0e36b24feeb030ca0e3040080e2
9218fceb005050e21b00000a18008de297108fe204208de2b04cfeeb0130a0e300308de50500a0e118108de2042398e50030
a0e39d21fbeb0050a0e118009de5000050e3a018fc1b00c395e50500a0e108108de20020a0e30130a0e340c09ce50fe0a0e1
1cff2fe1006085e50630a0e3883285e51c3098e57c3285e508009de5000050e39018fc1b014084e2c9ffffea28d08de2f041
bde8040398e5832bfdea01030405060708090a0b0eff0000000000108fe21eff2fe1465245455a45204f50504f4e454e5453
0000000007402de9d0e6fdeb0740bde8bfb0fdea
''')

def get(d,a):return struct.unpack_from('<I',d,CODE+a-BASE)[0]
def put(d,a,v):struct.pack_into('<I',d,CODE+a-BASE,v)
def checksum(d):
    size,=struct.unpack_from('<I',d,0x30)
    struct.pack_into('<I',d,0x18,sum(struct.unpack_from(f'<{size//4}I',d,CODE))&0xffffffff)

def patch(data):
    digest=hashlib.sha256(data).hexdigest()
    if digest==RESULT:sys.exit('This copy already has the full cheat menu.')
    if digest==RETAIL:sys.exit('This is the retail game. It cannot be patched, but it has its own cheats:\nin the main menu, or paused in a race, press 2 2 3 3 6 3 4.')
    d=bytearray(data)
    if len(d)<0x160000:sys.exit('6rbc.app is not the one from preview 2.0.157.')
    for a,old,research in RESEARCH:             # the research copy: back to the original first
        if get(d,a)==research:put(d,a,old)
    checksum(d)
    if hashlib.sha256(d).hexdigest()!=CLEAN:sys.exit('6rbc.app is not the one from preview 2.0.157, or it is modified.')
    for a,old,new in PATCHES:
        if get(d,a)!=old:sys.exit(f'Unexpected code at {a:#x}')
        put(d,a,new)
    size,=struct.unpack_from('<I',d,0x30)
    d[CODE+size:CODE+size]=NEW                  # new code after the old
    for o in (0x30,0x6c,0x70):                  # code size, start of the imports, start of the relocations
        struct.pack_into('<I',d,o,struct.unpack_from('<I',d,o)[0]+len(NEW))
    checksum(d)
    if hashlib.sha256(d).hexdigest()!=RESULT:sys.exit('Unexpected result.')
    return bytes(d)

def dump_files(src):
    if os.path.isdir(src):
        for folder,_,names in os.walk(src):
            for n in sorted(names):
                p=os.path.join(folder,n)
                with open(p,'rb') as f:yield os.path.relpath(p,src).replace(os.sep,'/'),f.read()
    else:
        with zipfile.ZipFile(src) as z:
            for i in z.infolist():
                if not i.is_dir():yield i.filename,z.read(i)

def main():
    ap=argparse.ArgumentParser(description='Full cheat menu for the Asphalt: Urban GT 2 preview on N-Gage.')
    ap.add_argument('dump');ap.add_argument('-o','--output');a=ap.parse_args()
    src=os.path.normpath(a.dump)
    if not os.path.isdir(src) and not zipfile.is_zipfile(src):sys.exit('The dump must be a .zip or a folder.')
    out=a.output or (src[:-4] if src.lower().endswith('.zip') else src)+' (Full Cheat Menu).zip'
    if os.path.abspath(out)==os.path.abspath(src):sys.exit('The output cannot be the dump itself.')
    files=list(dump_files(src));hits=[n for n,_ in files if ('/'+n.lower()).endswith('/'+APP)]
    if len(hits)!=1:sys.exit('There must be exactly one '+APP+' in the dump.')
    marker=[n for n,_ in files if ('/'+n.lower()).endswith('/'+MARKER)]
    files=[(n,patch(d) if n==hits[0] else d) for n,d in files]
    if len(marker)!=1:sys.exit('cwp.dat is missing in the dump.')
    files=[(n[:-5]+('X' if n[-5]=='P' else 'x')+n[-4:] if n==marker[0] else n,d) for n,d in files]
    part=out+'.part'
    try:
        with zipfile.ZipFile(part,'w',zipfile.ZIP_DEFLATED) as z:
            for n,d in files:z.writestr(n,d)
        os.replace(part,out)
    except BaseException:
        if os.path.exists(part):os.remove(part)
        raise
    print('Done:',out)

if __name__=='__main__':main()

# Source of the new code (ARM), placed at 0x101615b0. It needs no relocations.
#
# entries:
#  push {r4, r5, r6, r7, r8, lr}
#  sub sp, sp, #0x28
#  bl #0x100bdbfc               @ the game object
#  mov r1, #0
#  bl #0x100d9aa8
#  mov r7, r0
#  mov r4, #0
# loop:
#  adr r6, list                 @ list of entries
#  ldrb r6, [r6, r4]
#  cmp r6, #0xff
#  beq done
#  cmp r6, #0xe
#  bne add
#  mov r3, #0xb400              @ Raise Cop Level needs a race
#  add r3, r3, #0x60
#  ldr r3, [r7, r3]
#  cmp r3, #0
#  beq next
# add:
#  add r0, sp, #8
#  mov r1, r8
#  mov r2, r6
#  mov r3, #0
#  bl #0x100ea7bc               @ text of entry r6
#  mov r0, #0x300
#  add r0, r0, #4
#  bl #0x10067864               @ new menu widget
#  subs r5, r0, #0
#  beq free_name
#  add r0, sp, #0x18
#  adr r1, empty
#  add r2, sp, #4
#  bl #0x100f48f4               @ empty text
#  mov r3, #1
#  str r3, [sp]
#  mov r0, r5
#  add r1, sp, #0x18
#  ldr r2, [r8, #0x304]
#  mov r3, #0
#  bl #0x10029cc4               @ set up the widget
#  mov r5, r0
#  ldr r0, [sp, #0x18]
#  cmp r0, #0
#  blne #0x100678e0
#  ldr ip, [r5, #0x300]
#  mov r0, r5
#  add r1, sp, #8
#  mov r2, #0
#  mov r3, #1
#  ldr ip, [ip, #0x40]
#  mov lr, pc
#  bx ip                        @ give it its text
#  str r6, [r5]                 @ its number
#  mov r3, #6
#  str r3, [r5, #0x288]
#  ldr r3, [r8, #0x1c]
#  str r3, [r5, #0x27c]
# free_name:
#  ldr r0, [sp, #8]
#  cmp r0, #0
#  blne #0x100678e0
# next:
#  add r4, r4, #1
#  b loop
# done:
#  add sp, sp, #0x28
#  pop {r4, r5, r6, r7, r8, lr}
#  ldr r0, [r8, #0x304]
#  b #0x100ac4c4                @ back to the game
# list: .byte 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 255
# empty: .byte 0
# freeze_text:                  @ called instead of the empty text
#  adr r1, freeze
#  bx lr
# freeze: .asciz "FREEZE OPPONENTS"
# pause_menu:                   @ called instead of the routine that adds Exit game
#  push {r0, r1, r2, lr}
#  bl #0x100db22c               @ add CHEATS
#  pop {r0, r1, r2, lr}
#  b #0x100cd9f0                @ add Exit game
