import maya.cmds as cmds

#start the script job and put them in a list to kill them later
#it calls callback when an object is created and when the selection change
def start_job(callback):
    job_ids = []
    job_ids.append(cmds.scriptJob(event=["DagObjectCreated", callback]))
    job_ids.append(cmds.scriptJob(event=["SelectionChanged", callback]))
    return job_ids

#kill the job from the list
def kill_job(job_ids):
    for place_in_list in range(len(job_ids)):
        cmds.scriptJob(kill=job_ids[place_in_list])    