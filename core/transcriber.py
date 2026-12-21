import whisper

model = whisper.load_model("base")

# def format_time(seconds):
#     h, rem = divmod(int(seconds), 3600)
#     m, s = divmod(rem, 60)
#     return f""
# result = model.transcribe(str(audio), fp16=False)
# print(result["text"])