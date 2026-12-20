terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.1"
    }
  }
}

provider "docker" {}

# 1. Membuat Jaringan Virtual Khusus (Setara VPC Lokal)
resource "docker_network" "jaringan_cloud" {
  name = "vpc-ecommerce-lokal"
}

# 2. Mendaftarkan Image Flask yang sudah ada
resource "docker_image" "image_flask" {
  name         = "app-flask-observable:v4"
  keep_locally = true
}

# 3. Menyediakan Container Aplikasi Web secara Deklaratif
resource "docker_container" "web_server" {
  name         = "container-flask-terraform"
  image        = docker_image.image_flask.image_id
  network_mode = "bridge"

  ports {
    internal = 5000
    external = 8085
  }

  networks_advanced {
    name = docker_network.jaringan_cloud.name
  }

  lifecycle {
    ignore_changes = [
      network_mode,
      command,
      entrypoint,
      security_opts,
    ]
  }
}