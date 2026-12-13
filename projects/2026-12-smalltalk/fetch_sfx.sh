#!/bin/bash
# CC0 (public domain) sound effects for the small-talk reel: free for commercial use, no credit needed (owner, 1 Dec 2026: no synth bells).
# usage (repo root): bash projects/2026-12-smalltalk/fetch_sfx.sh   -> raw-footage/smalltalk/sfx/ (git-ignored)
set -e
D=raw-footage/smalltalk/sfx; mkdir -p $D/_z; cd $D
G="curl -sSL -A Mozilla/5.0"; O=https://opengameart.org/sites/default/files
for f in pop1.ogg pop2.ogg pop3.ogg pop4.ogg; do $G -o $f $O/$f; done          # "Pop Sounds"            opengameart.org/content/pop-sounds
$G -o bubble.ogg $O/pop.ogg                                                     # "Bubbles pop"           /content/bubbles-pop
$G -o bung.mp3 $O/bung_01.mp3                                                   # "Boings"                /content/boings
$G -o horn.wav $O/car2.wav                                                      # "Car signal"            /content/car-signal
$G -o bikehorn.wav $O/bicycle-horn-1.wav                                        # "Bicycle horn"          /content/bicycle-horn
$G -o ooh.ogg $O/oooooooooo.ogg                                                 # "Oooooooooooooo"        /content/oooooooooooooo
$G -o applause.wav $O/applause-clapping-church-crowd-immersive.wav              # "Applause in a large hall" /content/applause-in-a-large-hall-or-church
$G -o _z/sw.zip $O/swishes.zip && unzip -o -q _z/sw.zip -d _z/sw && cp _z/sw/swishes/swish-{1,3,5,9}.wav .   # "Swishes Sound Pack" /content/swishes-sound-pack
$G -o _z/ui.zip $O/UI_SFX_Set.zip && unzip -o -q _z/ui.zip -d _z/ui && cp _z/ui/{click1,click3,switch2,switch7}.wav .   # Kenney "UI SFX Set" /content/51-ui-sound-effects-buttons-switches-and-clicks
rm -rf _z; ls
