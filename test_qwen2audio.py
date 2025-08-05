import sys
import io
import numpy as np
import base64
import openai
import soundfile as sf

inwav = sys.argv[1]

with open(inwav,'rb') as f:
    audio_in = f.read()
 
def pack_wav(audio_bytes):
    io_buffer = io.BytesIO()
    sf.write(io_buffer, np.frombuffer(audio_bytes,dtype=np.int16), 16000, subtype='PCM_16', format='wav')
    io_buffer.seek(0)
    return io_buffer.getvalue()

def encode_base64_content(audio_bytes : bytes) -> str:
    """Encode a content retrieved from a remote url to base64 format."""
    result = base64.b64encode(audio_bytes).decode('utf-8')
    return result

#audio_base64 = encode_base64_content(pack_wav(audio_in))
audio_base64 = encode_base64_content(audio_in)
client = openai.Client(base_url="http://127.0.0.1:10097/v1/", api_key="None")

messages=[
         {"role": "user", 
          "content": [
            {"type": "input_audio", 
              "input_audio": {
                  "data": audio_base64,
                  "format": "wav"
              }
            },
            {"type": "text", 
             "text": "help me transcribe this audio"
            },
         ]},
     ]
response = client.chat.completions.create(
    messages=messages,
    model="qwen_audio",
    temperature=0,
    max_completion_tokens=512,
    logprobs=False,
)
print(response)
out_text = response.choices[0].message.content
