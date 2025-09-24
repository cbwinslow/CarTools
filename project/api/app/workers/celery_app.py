from celery import Celery
import os
broker = os.getenv("REDIS_URL","redis://redis:6379/0")
app = Celery("autoinspect", broker=broker, backend=broker)

@app.task
def example(x:int,y:int): return x+y
