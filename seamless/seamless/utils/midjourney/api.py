import requests
from django.conf import settings
from io import BytesIO
import random
import time

from config.utils import upload_to_storage, generate_presigned_url
from seamless.models import Image, APIRequestImages

headers = {
  "Authorization": settings.MIDJOURNEY_TOKEN_ID
}

def get_api_call(url):
  return requests.get(url, headers=headers)


def post_api_call(url, data):
  return requests.post(url, headers=headers, data=data)


def download_image_from_discord(url):
    response = requests.get(url)
    if response.status_code == 200:
        return BytesIO(response.content)
    else:
        print(f'Failed to download image {url} from Discord')
        return False


def save_image_to_model(s3_url, filename, width, height, size):
  try:
      image = Image(
        url=s3_url,
        name=filename,
        size=size,
        width=width,
        height=height,
      )
      image.save()
      return image
  except Exception as e:
    print(f'Cannot save image {filename} with error {e}')


def save_image_to_profile(img, msg_id):
  try:
      api_request = APIRequestImages.objects.get(
        message_id=msg_id
      )
      
      request_image = APIRequestImages(
        profile_api_request=api_request,
        image=img,
      )
      request_image.save()
      return True
  except Exception as e:
    print('Cannot save image to profile')
    return False

def get_application_command():
  url = 'https://discord.com/api/v10/channels/channel_id/application-commands/search?type=1&include_applications=true&query=imagine'
  resp = get_api_call(url)
  if not resp.ok:
    raise Exception('Unable to get application command');
  
  application_data = resp.json()
  command = application_data["application_commands"][0]
  application_id = command["application_id"]
  return application_id, command


def interactions_post(prompt):
  try:
      application_id, command = get_application_command()
      session_id = random.randint(0, 1000000000)
      url = 'https://discord.com/api/v10/interactions'
      prompt = prompt
      data = {
        "type": 2,
        "application_id": application_id,
        "guild_id": settings.MIDJOURNEY_SERVER_ID,
        "channel_id": settings.MIDJOURNEY_CHANNEL_ID,
        "session_id": session_id,
        "data": {
          "version": command["version"],    
          "id": application_id,
          "name": "imagine",
          "type": 1,
          "options": [
            {
              "type": 3,
              "name": "prompt",
              "value": prompt,
            }
          ],
          "application_command": command,
        }
      }
      res = post_api_call(url, data)
      # Does this return message id to pass into the next request?
      print(res.json())
      if not res.ok:
        return None
      return res
  except Exception as e:
    print('Cannot post request to MidJourney', e)
    return None

  
def retrieve_image_commands():
  channel_id = settings.MIDJOURNEY_CHANNEL_ID
  url = f'https://discord.com/api/v10/channels/{channel_id}/messages'
  res = get_api_call(url)
  if not res.ok:
    return {'Error': 'Unable to return image command'}
  else:
    data = res.json()
    # top 50 images with the most recent ones first
    # loop until components array is empty
    for img in data:
      # while len(img.get('components', [])) > 0:     #img variable is a dictionary
      #   time.sleep(10)  # time is in seconds       #This loops generates an infinite loop.
      attachments_list = img.get('attachments', [])
      if not attachments_list or len(attachments_list) == 0:
        raise Exception("Image url not received from Midjourney")
      
      img_message_id = img.get('id', None)
      if not img_message_id:
        raise Exception("Msg Id not received")
      
      first_attachment = attachments_list[0]
      img_url = first_attachment.get('url')
      img_name = first_attachment.get('filename')
      # Attempt to download the image
      downloaded_img = download_image_from_discord(img_url)
      if not downloaded_img:
            raise Exception("Failed to download image from midjourney")
      
      upload_url = upload_to_storage(
          downloaded_img,
          img_name
        )
      if not upload_url:
        raise Exception(f"Failed to upload file to S3")
        
        
      img_size = first_attachment.get('size')
      img_width = first_attachment.get('width')
      img_height = first_attachment.get('height')
      save_success = save_image_to_model(
          upload_url,
          img_name,
          img_width,
          img_height,
          img_size,
        )
      if not save_success:
        raise Exception(f"Failed to save uploaded file to image model")
      
      linked_to_profile_request = save_image_to_profile(
        save_success,
        img_message_id
      )

      if not linked_to_profile_request:
        raise Exception(f"Failed to save image file to profile api request")

      presigned_response = generate_presigned_url(
        img_name
      )
      if not presigned_response:
        raise Exception(f"Failed to get presigned url for: {img_name}")

      return presigned_response
    
      # try:
      #   downloaded_img = download_image_from_discord(
      #     img_url
      #   )
      #   if not downloaded_img:
      #     raise Exception(f"Failed to download image from midjourney")
        
        # upload_url = upload_to_storage(
        #   downloaded_img,
        #   img_name
        # )
        # if not upload_url:
        #   raise Exception(f"Failed to upload file to S3")
        
        # save_success = save_image_to_model(
        #   upload_url,
        #   img_name,
        #   img_width,
        #   img_height,
        #   img_size,
        # )
        # if not save_success:
        #   raise Exception(f"Failed to save uploaded file to image model")
        
        # linked_to_profile_request = save_image_to_profile(
        #   save_success,
        #   img_message_id
        # )

        # if not linked_to_profile_request:
        #   raise Exception(f"Failed to save image file to profile api request")

        # presigned_response = generate_presigned_url(
        #   img_name
        # )
        # print("presigned url generated successfully", presigned_response)
        # if not presigned_response:
        #   raise Exception(f"Failed to get presigned url for: {img_name}")

        # return presigned_response
    # except Exception as e:
    #   print(e)

  return
