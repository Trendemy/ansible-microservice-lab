# Lab Instructions: Ansible Advanced Lab – Microservice Deployment

## Prerequisites

- Vagrant installed
- VirtualBox or similar provider
- Ansible installed on your controller node
- GitHub account for storing your lab

---

## Step 1: Setup Vagrant Environment

- Create a Vagrantfile with 1 controller (192.168.56.10) and 2 app servers (192.168.56.11, 192.168.56.12)

## Step 2: Ansible Project Structure

- Follow the directory layout provided in README.md

## Step 3: Implement Roles

- `docker/`: install Docker and Docker Compose
- `flask_app/`: deploy Flask app via docker-compose (templated)
- `redis/`: deploy Redis conditionally
- `firewall/`: optionally configure firewall rules

## Step 4: Use Ansible Vault

- Create `vault/secrets.yml` and encrypt with `ansible-vault encrypt`
- Store sensitive data like DB password, secret keys, etc.

## Step 5: Use Advanced Features

- Use `handlers` to restart Docker containers
- Use `tags` for selective task execution
- Use `loop` to iterate over file copies or packages
- Use `when` conditions to optionally skip tasks
- Use Jinja2 templates to generate `.env` and `docker-compose.yml`

## Step 6: Final Playbook

- Combine all roles in `site.yml`
- Test with `--check`, `--diff`, and `--tags`

## Step 7: CI/CD Integration

- Use GitHub Actions to run syntax check and `ansible-lint`
- Or create a Jenkins pipeline to deploy via Ansible
