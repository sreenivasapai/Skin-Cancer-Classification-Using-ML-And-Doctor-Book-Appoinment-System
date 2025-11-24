// predict.js
const session = new onnx.InferenceSession();
const canvas = document.createElement('canvas');
const ctx = canvas.getContext('2d');

async function loadModel() {
await session.loadModel("/static/resnet_model.onnx");
  console.log("ONNX model loaded!");
}
loadModel();

function preprocess(imageData) {
  const { data, width, height } = imageData;
  const arr = new Float32Array(3 * width * height);
  for (let i = 0; i < width * height; i++) {
    arr[i] = data[i*4]   /255;
    arr[i+width*height] = data[i*4+1]/255;
    arr[i+2*width*height] = data[i*4+2]/255;
  } //imageData contains raw RGBA pixel data from canvas.
    // arr is a float array shaped like [3, 224, 224] (RGB channels flattened).
  return arr;
} //Extracts RGB values and normalizes them to 0–1.
   // Converts from RGBA to CHW format expected by ONNX model:
   // C = 3 (RGB), H = 224, W = 224

function analyzeSkin() {
  const img = document.getElementById("previewImg");
  if (!img.src) return alert("Please upload an image first.");
//Checks if an image has been uploaded. If not, shows an alert.
  canvas.width = 224; canvas.height = 224;
  ctx.drawImage(img, 0, 0, 224, 224); //Resizes image to 224x224 and draws it on the canvas.

  const inputTensor = new onnx.Tensor(preprocess(ctx.getImageData(0,0,224,224)), 'float32', [1,3,224,224]);

  session.run([inputTensor]).then(outputMap => {
    const data = outputMap.values().next().value.data;//Runs inference on the input tensor.Returns a map of output tensor(s) from the model.
    const idx = data.indexOf(Math.max(...data)); //Gets the index of the class with highest confidence (predicted class).
    const conf = (Math.max(...data)*100).toFixed(2);//Converts confidence score to a percentage and formats to 2 decimal places.
    document.querySelector('.diagnosis').innerText  = `Predicted Class: ${idx}`;
    document.querySelector('.confidence').innerText = `Confidence: ${conf}%`;
    document.querySelector('.progress').style.width = `${conf}%`;
    //Updates diagnosis, confidence text, and progress bar width.
    document.getElementById('predictionResult').style.display = 'block';//Makes the prediction result box visible
    document.getElementById('fileInput').addEventListener('change', handleImageUpload);

  });
}
