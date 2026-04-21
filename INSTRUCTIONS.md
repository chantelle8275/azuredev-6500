# VS Code for the Web - Azure AI Foundry (Text-to-Speech)

This sample synthesizes speech from text and saves audio to `output_audio.wav`.

Dependencies are installed automatically when you open this sample.

## Environment variables

| Name                        | Required | Description                                                                                    |
| --------------------------- | -------- | ---------------------------------------------------------------------------------------------- |
| `AZURE_SPEECH_ENDPOINT`     | Yes      | Speech endpoint for your resource.                                                             |
| `AZURE_SPEECH_VOICE_NAME`   | Yes      | Voice short name selected in the playground.                                                   |
| `AZURE_RESOURCE_ID`         | Yes      | ARM resource ID of the Speech resource. Required for token-based authentication.               |
| `AZURE_SPEECH_KEY`          | No       | API key. Leave empty to use default Azure credential.                                          |
| `AZURE_SPEECH_ENDPOINT_ID`  | No       | Custom voice endpoint ID when using custom voice deployment.                                   |
| `AZURE_SPEECH_AUDIO_OUTPUT` | No       | `file` (default) saves to `output_audio.wav`. Set to `device` for local audio output playback. |

## Run the sample

Open a terminal (<kbd>Ctrl</kbd>+<kbd>`</kbd>) and run:

```bash
python codeSample.py
```

## Local desktop speaker playback (optional)

To play audio through your local audio device instead of saving to a file, set in `.env`:

```
AZURE_SPEECH_AUDIO_OUTPUT="device"
```

## Troubleshooting

- Ensure `AZURE_SPEECH_ENDPOINT` and `AZURE_SPEECH_VOICE_NAME` are set.
- If `AZURE_SPEECH_KEY` is empty, this sample uses `DefaultAzureCredential`. Run `az login` or set appropriate environment credentials.
- If synthesis fails for custom voice, verify `AZURE_SPEECH_ENDPOINT_ID` matches your deployed custom voice endpoint.

## Learn more

- [Azure Speech Services Documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Speech SDK Python Reference](https://learn.microsoft.com/en-us/python/api/azure-cognitiveservices-speech/)
