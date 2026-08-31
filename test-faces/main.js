import fs from 'fs';
import FormData from 'form-data';
import axios from 'axios';

// const image1Path = '/opt/oplex/qorfin_lib/test-faces/s1.jpg';
// const image2Path = '/opt/oplex/qorfin_lib/test-faces/j2.jpg';
const image1Path = '/Users/jaseel/Desktop/qorfin_lib/test-faces/s1.jpg';
const image2Path = '/Users/jaseel/Desktop/qorfin_lib/test-faces/j2.jpg';

async function compareImages() {
  try {
    const form = new FormData();

    form.append('image1', fs.createReadStream(image1Path));
    form.append('image2', fs.createReadStream(image2Path));

    const response = await axios.post(
      'http://46.202.162.86:2701/compare',
      // 'http://localhost:2701/compare',
      form,
      {
        headers: form.getHeaders(),
      },
    );

    console.log('Result:');
    console.log(response.data);
  } catch (error) {
    if (error.response) {
      console.error('Python API error:');
      console.error(error.response.data);
    } else {
      console.error('Request error:', error.message);
    }
  }
}

compareImages();