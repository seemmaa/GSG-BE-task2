import multiprocessing # multi-process for CPU/GPU bound tasks
import queue
import time

class Worker(multiprocessing.Process):
    def __init__(self, job_queue, out_queue, gpu_id=None):
        super().__init__()
        self.job_queue = job_queue
        self.out_queue = out_queue
        self.gpu_id = gpu_id

    def run(self):
        while True:
            job = self.job_queue.get()
            if job is None:
                break
            # processing:  load image into memory (2GB), run GPU/cpu steps
            # send result back
            result = process_image(job.path, gpu_id=self.gpu_id)
            self.out_queue.put(result)

def process_image(path, gpu_id=None):
    # perform resize/filters using GPU aware lib 
    pass

def start_worker_pool(num_workers, gpu_map=None):
    job_q = multiprocessing.Queue()
    out_q = multiprocessing.Queue()
    workers = []
    for i in range(num_workers):
        w = Worker(job_q, out_q, gpu_id=(gpu_map[i] if gpu_map else None))
        w.start()
        workers.append(w)
    return job_q, out_q, workers

# queue ingestion service: accepts uploads, enqueues, responds with job id
