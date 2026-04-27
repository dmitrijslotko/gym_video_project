variable "general" {
  type = object({
    project   = string
    component = string
  })

  description = <<DESC
    General information for deployment. Provided values will be used to generate resource names and tags.
      - project: Team internal project name;
      - component: Represent the specific Software Component/Product that the resources are allocated to.
  DESC

  validation {
    condition = alltrue([
      can(regex("^[a-z0-9-_]*$", var.general.project)),
      can(regex("^[a-z0-9-]*$", var.general.component)),
    ])
    error_message = "For the values only a-z, 0-9 and '-' are allowed."
  }
}

variable "tags" {
  type        = map(string)
  default     = {}
  description = <<DESC
    Map of custom tags to add to all resources (where applicable).
    This map will be appended to default global tags generated from `general` and `cicd` variables,
    where values from default global tags will prevail in case of overlapping keys.
  DESC
}

variable "cicd" {
  type = object({
    environment = string
    git_url     = string
    git_branch  = optional(string)
    git_tag     = optional(string)
  })
  description = "Parameters passed by CI/CD pipeline"
}