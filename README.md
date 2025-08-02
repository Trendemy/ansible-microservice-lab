# Ansible Advanced Lab – Microservice Deployment

## Objectives

- Organize a complete Ansible project with reusable roles
- Deploy a Dockerized microservice using Ansible
- Use advanced Ansible features: roles, vault, variables, facts, templates, tags, handlers, conditionals, loops,...
- Automate deployment pipeline with GitHub Actions and Jenkins

## Structure

```
ansible-microservice-lab/
├── ansible.cfg
├── inventory/
│   └── hosts.ini
├── group_vars/
│   ├── all.yml
│   └── app_servers.yml
├── roles/
│   ├── docker/
│   ├── flask_app/
│   ├── redis/
│   └── firewall/
├── templates/
│   ├── docker-compose.yml.j2
│   └── .env.j2
├── vault/
│   └── secrets.yml (vault encrypted)
├── site.yml
└── .github/workflows/validate-ansible.yml
```

## Usage

1. Spin up your Vagrant environment with 1 controller and 2 app servers
2. Develop roles inside `roles/` directory
3. Configure your `site.yml` to call appropriate roles
4. Encrypt secrets with `ansible-vault`
5. Run `ansible-playbook -i inventory/hosts.ini site.yml`
