"""
This script utilizes the ElevenLabs Text-to-Speech (TTS) API to generate speech from text.
API documentation: https://api.elevenlabs.io/docs

Citation:
ElevenLabs. (n.d.). Voice synthesis and text-to-speech solutions. Retrieved from https://www.elevenlabs.io
"""

import os
from elevenlabs import ElevenLabs, save
import edge_tts
import asyncio

api_key: str = os.environ['ELEVENLABS_API_KEY']

client = ElevenLabs(api_key=api_key)


async def elevenlabs_text_to_speech(word: str, output_location: str) -> None:
  """
  Converts a given word into speech using ElevenLabs Text-to-Speech API and saves it as an MP3 file.

  ## Parameters:
      word (str): The text to convert into speech.
      output_location (str): The location to save the generated MP3 file.

  ## Example:
    text_to_speech("Python", "Python.mp3")

  ### Acknowledgment:
      This functionality is powered by the ElevenLabs API.
  """
  print(f'Generating speech from word: {word}')
  speech = client.text_to_speech.convert(
    voice_id='21m00Tcm4TlvDq8ikWAM',
    output_format='mp3_44100_128',
    text=word,
    model_id='eleven_turbo_v2_5',
    language_code='de',
  )
  print(f'Saving mp3 to {output_location}')
  save(speech, f'{output_location}')


async def edge_text_to_speech(word: str, output_location: str) -> None:
  """
  Converts a given word into speech using Edge TTS and saves it as an MP3 file.

  ## Parameters:
      word (str): The text to convert into speech.
      output_location (str): The location to save the generated MP3 file.

  ## Example:
      asyncio.run(text_to_speech("Python", "Python.mp3"))

  ### Acknowledgment:
      This functionality is powered by Microsoft's Edge TTS.
  """
  print(f'Generating speech from word: {word}')

  voice = 'de-DE-KatjaNeural'
  tts = edge_tts.Communicate(text=word, voice=voice)

  print(f'Saving mp3 to {output_location}')
  await tts.save(output_location)


TTS_METHODS = {'edge': edge_text_to_speech, 'elevenlabs': elevenlabs_text_to_speech}


async def _text_to_speech(word: str, output_location: str, method: str = 'edge') -> None:
  """
  Converts text to speech using the specified method.

  ## Parameters:
      word (str): The text to convert.
      output_location (str): The file path for the MP3 output.
      method (str): The TTS engine to use ("edge" or "elevenlabs"). Defaults to "edge".

  ## Example:
      asyncio.run(text_to_speech("Hallo", "output.mp3", method="elevenlabs"))
  """
  if method not in TTS_METHODS:
    raise ValueError(f"Invalid method '{method}'. Choose from {list(TTS_METHODS.keys())}")

  print(f'Using {method} TTS for: {word}')
  await TTS_METHODS[method](word, output_location)


def text_to_speech(word: str, output_location: str, method: str = 'edge') -> None:
  """
  Synchronous wrapper for text_to_speech. Allows calling without asyncio.

  ## Parameters:
      word (str): The text to convert.
      output_location (str): The file path for the MP3 output.
      method (str): The TTS engine to use ("edge" or "elevenlabs"). Defaults to "edge".
  """
  asyncio.run(text_to_speech(word, output_location, method))


if __name__ == '__main__':
  asyncio.run(edge_text_to_speech('Tiger', 'audio-edge/Tiger.mp3'))
