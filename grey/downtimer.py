import time

queue = []

def add(task, name=None):
	if name is None:
		name = id(task)
	queue.append((name, task))
	return name

def remove(name_or_task):
	queue[:] = [(name, task) for name, task in queue if name != name_or_task and task is not name_or_task]

def sort(key):
	queue.sort(key = lambda item: key(item[0]))

def run(dt = None, mustkey = None):
	t0 = time.time()
	tend = None if dt is None else t0 + dt
	while queue:
		name, task = queue[0]
		must = tend is None or (mustkey is not None and mustkey(name))
		while must or time.time() < tend:
			try:
				next(task)
			except StopIteration:
				queue.pop(0)
				break
		else:
			return

class Task:
	def __init__(self, name = None, run = None):
		if run is not None:
			self.run = run
		self.task = self.run()
		self.name = add(self.task, name = name)
	def remove(self):
		remove(self.task)
	def run(self):
		raise NotImplementedError
