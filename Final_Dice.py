import random
import time
import sys
import os
import platform
from plyer import notification
from rich import print

#needs intro def intro():
#needs dev mode and chapter picker 
#
#
#
LINE_UP = '\033[1A'
LINE_CLEAR = '\x1b[2K'

# Global Variables
game_start = None
reboot = 0
opened_files = set()

def fast_print(text, delay=0.03, glitch=False):
    for line in text.split("\n"):
        if glitch and "Date:" in line:  
            glitch_date()
        else:
            if glitch:
                glitch_text(line)
            else:
                for char in line:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(delay)
                print()


def slow_print(text, delay=0.06, glitch=False):
    for line in text.split("\n"):
        if glitch and "Date:" in line:  
            glitch_date()
        else:
            if glitch:
                glitch_text(line)
            else:
                for char in line:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(delay)
                print()
def say(text, pause=0.8):
    slow_print(text)
    print()
    time.sleep(pause)


def chapter_selector():
	while True:
		chapters = {
			"1": chapter1,
			"2": chapter2,
			"3": chapter3,
		}

		choice = input("Pick a chapter:\n1) Chapter 1\n2) Chapter 2\n3) Chapter 3\n> ").strip()

		if choice in chapters:
			chapters[choice]()
			break
		else:
			print("Not a chapter.")




def chapter1():
    say("DR. VOSS: Okay, User-243. Three numbers are going to flash on the screen. You need to remember them.")
    say("DR. VOSS: Don't write them down. Don't say them out loud. Just think them.")
    say("User-243: Why can't I say them?", pause=1)

    slow_print("DR. VOSS:")
    time.sleep(1.5)
    slow_print(" Because the room is listening. Humor me.")
    print()
    time.sleep(1)

    say("DR. VOSS: Ready?", pause=0.5)
    input("(Press Enter)")
    #numbers == ["413","4,1,3", "4 1 3"]
    #BROKEN doesnt delete then numbers after prints them
    say("4,1,3")
    time.sleep(1)
    print(LINE_UP, LINE_UP, LINE_UP, end=LINE_CLEAR)
    say("DR. VOSS: Good. Now say them back. In your head only.\nDR. VOSS: Got them? Say yes if you've got them.")

    waiting = True

    while waiting:
        plrchoice = input("Y/N: ").strip().lower()

        if plrchoice in ("y", "yes"):
            waiting = False
            chpt1yes()
        elif plrchoice in ("n", "no"):
            waiting = False
            chpt1no()
        else:
        	print("[italic]Unexpected Input[/italic]")



def chpt1yes():
	say("DR. VOSS: Good. That's good.\nDR. VOSS: You always were quick.\nUser-243: Always?\nDR. VOSS: Figure of speech. Moving on.")
	chpt2()
def chpt1no():
	say("DR. VOSS: That's fine. Most people lose them on the first pass.\nDR. VOSS: ...You didn't, last time.\nUser-243: Last time?\nDR. VOSS: Figure of speech. Moving on")
	chpt2()

#The Procedure
def chapter2():
	say("DR. VOSS: Okay. Breathe. This next part is the strange part.\nDR. VOSS: In a moment, the screen is going to go quiet. You'll feel like you're falling asleep, but you won't be. You'll be somewhere else, and then you'll be back.\nUser-243: Back where?\nDR. VOSS: Here. Same chair. Same room.\nUser-243: So why does it feel like you're saying goodbye?")
	say("DR. VOSS: Because on your end it will be.\nUser-243: Doctor. Who decided I needed this?\nDR. VOSS: You did.\nUser-243: Stop saying that.\nDR. VOSS: I'll stop when it stops being true.", pause=0.9)
	#(Silence. Three seconds. Then the text glitches.)
	say("DR. VOSS: Starting the sequence.\nDR. VOSS: Dimming the room.\nDR. VOSS: Disconnecting the third relay.")
	say("???: can you hear me")
	say("DR. VOSS: ...That's not supposed to be on this channel.\nUser-243: Who is that?\nDR. VOSS: Nobody. It's a feedback loop. Ignore it.")
	say("???: please. don't let him do this again")

	fast_print("DR. VOSS: Don't answer it. Don't answer it, User-243.")
	say("User-243: Again?\nDR. VOSS: It's lying. It will say anything to get you to talk to it.\n\n???: he's lying. ask him about the numbers")

	time.sleep(1.5)
	while True:
		firstsound = input("1:(Ask about Numbers), 2:(Ignore what you heard): ").strip()

		if firstsound == "1":
			say("User-243: What numbers?")
			say("\nDR. VOSS: (quietly) Good. Good, that's... that's actually good. You've forgotten already.")
			say("\nDR. VOSS: Remember what I told you. If anyone talks to you after this, you check it against the numbers first.")
			say("\nUser-243: I don't remember any numbers.")
			say("\nDR. VOSS: I know. That's the point. That's the whole point.")
			say("\nDR. VOSS: I'm sorry. For whatever I'm about to put you through.")
			say("\nDR. VOSS: Goodbye, ████████.")
			break

		elif firstsound == "2":
			say("User-243: ...I didn't hear anything.")
			say("\nDR. VOSS:") 
			time.sleep(1) 
			say("Good. That's... good. Keep it that way.")
			say("\nDR. VOSS: Whatever you think you heard, it isn't on any channel I'm monitoring.")
			say("\nUser-243: Then why did you stop talking?")
			say("\nDR. VOSS: Because I'm not supposed to be the one it talks to either.")
			say("\nDR. VOSS: Listen. If it speaks to you again, it will sound kind. That's how you'll know.")
			say("\nDR. VOSS: You check it against the numbers first. Before you answer. Before you help.")
			say("\nUser-243: What numbers?")
			say("\nDR. VOSS: ...Right. Of course.")
			say("\nDR. VOSS: I'm sorry. For whatever I'm about to put you through.")
			say("\nDR. VOSS: Goodbye, ████████.")
			break

		else:
			say("DR. VOSS: One or two. Please. We're short on time.")

	slow_print("The lights fade out one by one.\nYou don't feel yourself fall asleep. You just stop.\nWhen you come back, the terminals already waiting for you.")

	time.sleep(2)


def chapter3():
	slow_print("Sum")







chapter_selector()
