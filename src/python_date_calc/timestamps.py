from datetime import datetime, timezone

now = datetime.now()
now_utc = datetime.now(timezone.utc)

print(f"Unix:        {int(now.timestamp())}")
print(f"ISO 8601:    {now.astimezone().isoformat()}")
print(f"UTC:         {now_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")
print(f"Local:       {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Readable:    {now.strftime('%B %d, %Y %I:%M:%S %p')}")
