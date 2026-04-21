"""
For more samples please visit https://github.com/Azure-Samples/cognitive-services-speech-sdk
"""

import azure.cognitiveservices.speech as speechsdk
import os
from dotenv import load_dotenv
from urllib.parse import urlparse

if __name__ == "__main__":
    # Load environment variables
    load_dotenv('./.env', override=True)

    # Set up the speech config using resource endpoint
    endpoint_url = os.environ.get("AZURE_SPEECH_ENDPOINT")
    speech_key = os.environ.get("AZURE_SPEECH_KEY", "")
    voice_name = os.environ.get("AZURE_SPEECH_VOICE_NAME", "")
    endpoint_id = os.environ.get("AZURE_SPEECH_ENDPOINT_ID", "")
    audio_output = os.environ.get("AZURE_SPEECH_AUDIO_OUTPUT", "file").lower()

    if not endpoint_url:
        raise ValueError("Please set AZURE_SPEECH_ENDPOINT in your .env file.")
    if not voice_name:
        raise ValueError("Please set AZURE_SPEECH_VOICE_NAME in your .env file.")

    # Strip project path — Speech SDK needs the base host only
    parsed = urlparse(endpoint_url)
    base_endpoint = f"{parsed.scheme}://{parsed.netloc}"

    # Authenticate: use API key if provided, otherwise use Azure token credential
    if speech_key:
        speech_config = speechsdk.SpeechConfig(subscription=speech_key, endpoint=base_endpoint)
    else:
        from azure.identity import DefaultAzureCredential
        resource_id = os.environ.get("AZURE_RESOURCE_ID", "")
        credential = DefaultAzureCredential()
        token = credential.get_token("https://cognitiveservices.azure.com/.default")
        speech_config = speechsdk.SpeechConfig(endpoint=base_endpoint)
        speech_config.authorization_token = f"aad#{resource_id}#{token.token}"

    speech_config.speech_synthesis_voice_name = voice_name

    # Set custom voice endpoint ID if provided (for custom voice deployments)
    if endpoint_id:
        speech_config.endpoint_id = endpoint_id

    # Configure audio output: "file" saves to WAV, "device" plays through local audio output
    output_file = "output_audio.wav"
    if audio_output == "device":
        audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)
    else:
        audio_config = speechsdk.audio.AudioOutputConfig(filename=output_file)

    speech_synthesizer = speechsdk.SpeechSynthesizer(
        speech_config=speech_config,
        audio_config=audio_config,
    )

    text = "Hello, welcome to Azure AI Foundry!"

    result = speech_synthesizer.speak_text_async(text).get()
    # Check result
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        if audio_output == "device":
            print("Speech synthesized for text [{}] to audio device".format(text))
        else:
            print("Speech synthesized for text [{}] to file [{}]".format(text, output_file))
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation_details = result.cancellation_details
        print("Speech synthesis canceled: {}".format(cancellation_details.reason))
        if cancellation_details.reason == speechsdk.CancellationReason.Error:
            print("Error details: {}".format(cancellation_details.error_details))
