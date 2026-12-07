#import matplotlib as plt
from music21 import converter, midi, stream
#from midi2audio import FluidSynth

# 1. Define the ABC notation as a string
# X: Tune reference number; T: Tune title; M: Meter; L: Default note length; K: Key
abc_notation = """
X:1
T:My Simple Tune
M:4/4
L:1/4
K:C
CDEF|G2G2|A4|G2F2|E4|]
"""

# 2. Parse the ABC notation string into a music21 Stream object
# The converter module handles the parsing of various formats including ABC
#try:
score = converter.parse(abc_notation)
print("Successfully parsed the ABC notation into a music21 stream object.")
    
    # 3. Output the score in a desired format
    # This example writes the score to a MIDI file
output_path = score.write('midi', fp='output_tune.mid')
print(f"Tune written to MIDI file: {output_path}")
#FluidSynth().play_midi('output_tune.mid')

    # To show the score as sheet music (requires external software/setup)
#score.plot() 

    # To play the score as MIDI directly (requires a configured MIDI player)
#score.show('midi')

#except Exception as e:
    #print(f"An error occurred: {e}")
    #print("Ensure you have the necessary external software configured for 'show' or 'write' commands.")

