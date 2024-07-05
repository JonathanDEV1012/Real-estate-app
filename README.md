# seamless-django

## Install on local machine ##

setup environment variables before running the project. (alternatively you can use .env file which needs to be named seamless.env and located in the seamless directory eg.: `seamless/seamless.env`)
```

# (used for s3)
export AWS_ACCESS_KEY_ID='your-aws-access-key-id' 
export AWS_SECRET_ACCESS_KEY='your-aws-secret-access-key'

```
docker-compose to run the project.
```
docker-compose up
```


# Generate Schema
./manage.py generateschema --file openapi-schema.ymls