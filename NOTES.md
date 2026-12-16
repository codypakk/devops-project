# Project Notes

## Day 1

- setup tools (docker, terraform, ansible, aws cli)
- created github repo
- setup .gitignore
- created a $5 monthly budget alert on aws

_Key Commands_

```bash
git status
git add .
git commit -m "message"
git push
git pull

aws sts get-caller-identity
```

## Day 2

- built fastapi app with `/health`, `/users` (POST and GET) routes
- created a dockerfile
- created docker-compose.yml
- set .env variables

_Concepts_

- Why 0.0.0.0 inside a container, not 127.0.0.1.
- Layer caching: dependencies first, code second.
- Why run as non-root.
- WORKDIR and COPY paths: the source is relative to the build context, the destination is inside the container.
- Container hostnames: service names are DNS names on the compose network.
- Volumes: why data survives docker compose down but not down -v.
- Secrets: .env out of git, .env.example in.
- depends_on only waits for start, not ready.

_Commands_

```bash
# Dockerfile level
docker build -t devops-app .
docker run --rm -p 8000:8000 devops-app
docker run --rm devops-app whoami          # check the user
docker run --rm devops-app ls -la /app     # look inside an image

# Compose
docker compose config                      # validate the file
docker compose up --build -d               # build and start in the background
docker compose ps                          # what's running
docker compose logs app                    # app logs (add -f to follow)
docker compose logs db
docker compose exec db psql -U <user> -d <db>   # SQL shell in the DB
docker compose down                        # stop and remove containers, keep data
docker compose down -v                     # also delete volumes (wipes the DB)

# uv
uv add <package>      uv sync      uv run <command>

# Testing
curl -i localhost:8000/health
```

## Day 3

_Commands_

```bash
terraform fmt   # format .tf files
terraform init  # creates .terraform.lock.hcl and .terraform/
terraform validate  # validates the configuration
terraform plan  # generates the execution plan for the resources
terraform apply # executes the plan and creates the resources
terraform output # prints the outputs in outputs.tf
terraform state list # prints every resource terraform is tracking in the terraform.tfstate file
```
