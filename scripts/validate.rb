require "json"
require "yaml"

Dir.chdir(File.expand_path("..", __dir__))
catalog = JSON.parse(File.read(".agents/plugins/marketplace.json"))
abort "Unexpected marketplace" unless catalog["name"] == "personal-harness"
entry = catalog.fetch("plugins").fetch(0)
name = "personal-engineering"
root = "./plugins/#{name}"
abort "Expected one #{name} plugin" unless catalog["plugins"].size == 1 && entry["name"] == name
abort "Unexpected plugin source" unless entry["source"] == { "source" => "local", "path" => root }
abort "Unexpected install policy" unless entry["policy"] == { "installation" => "AVAILABLE", "authentication" => "ON_INSTALL" }

plugin = JSON.parse(File.read("#{root}/plugin.json"))
abort "Unexpected schema" unless plugin["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
abort "Plugin name mismatch" unless plugin["name"] == name
abort "Expected a release version" unless /\A(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}\z/.match?(plugin["version"])
abort "Missing description" if plugin.fetch("description").strip.empty?

skills = Dir.glob("#{root}/skills/*")
abort "Missing diagnostic" unless skills.include?("#{root}/skills/harness-version")
skills.each do |dir|
  path = "#{dir}/SKILL.md"
  parts = File.read(path).match(/\A---\n(.+?)\n---\n(.*)\z/m)
  abort "Missing frontmatter or instructions in #{path}" unless parts && !parts[2].strip.empty?
  metadata = YAML.safe_load(parts[1])
  skill = metadata.fetch("name")
  abort "Invalid skill name in #{path}" unless skill == File.basename(dir) && skill.size <= 64 && /\A[a-z0-9]+(?:-[a-z0-9]+)*\z/.match?(skill)
  description = metadata.fetch("description")
  abort "Invalid description in #{path}" unless description.is_a?(String) && description.strip.size.between?(1, 1024)
end
puts "#{name} #{plugin['version']}: #{skills.size} skill(s) validated"
