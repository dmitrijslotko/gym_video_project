general = {
  project   = "gym-video"
  component = "footage"
}

# Note: below configuration is required only for terraform local actions and is overriden when
# deploying via CI/CD pipeline.
cicd = {
  environment = "stg"
  git_url     = "local"
  git_branch  = ""
  git_tag     = ""
}
