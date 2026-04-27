locals {
  ## GENERAL
  aws_account_id = data.aws_caller_identity.current.account_id
  aws_region     = data.aws_region.current.name

  general = {
    project     = var.general.project
    component   = var.general.component
    environment = var.cicd.environment
  }

  compliant_project_name = replace(var.general.project, "_", "-")

  resource_prefix = "${local.general.project}-${local.general.environment}"

  ## OTHER
  global_tags = merge(
    var.tags,
    local.general,
    { git_url = var.cicd.git_url }
  )
}
