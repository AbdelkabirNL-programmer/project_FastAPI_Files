from fastapi import FastAPI, Form, HTTPException
import os
app = FastAPI()

@app.get("/get_content_file")
async def get_content_File(filename:str):
    with open(filename, "r") as file:
        content = file.read()
    return {
        "filename":filename,
        "content":content
    }
@app.put("/put_content")
def put_content(
        filename:str=Form(...),
        content:str=Form(...)
):
    with open(filename, "w") as file:
        file.write(content)
    return {"message": "File updated successfully",
        "filename": filename
    }

@app.delete("/delete_file")
def delete_file(
   filename:str=Form(...)
):
    if not os.path.exists(filename):
        raise HTTPException(status_code=404, detail="The File Not Found")
    os.remove(filename)
    return {"message":"File deleted successfully"}
