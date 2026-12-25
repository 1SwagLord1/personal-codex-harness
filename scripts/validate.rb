require "json"
require "yaml"
require "open3"
require "rubygems/version"

def git(*args)
  output, status = Open3.capture2("git", *args)
  abort "Cannot check plugin history" unless status.success?
  output.strip
end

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
release = /\A(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}\z/
abort "Expected a release version" unless release.match?(plugin["version"])
abort "Missing description" if plugin.fetch("description").strip.empty?

if (base = ENV["PLUGIN_BASE"])
  abort "Invalid comparison SHA" unless /\A[0-9a-f]{40}\z/.match?(base)
  # GitHub sends an all-zero previous SHA on the first push of a branch.
  base = git("merge-base", "HEAD", "origin/main") if base == "0" * 40
  unless git("diff", "--name-only", base, "HEAD", "--", root).empty?
    previous = JSON.parse(git("show", "#{base}:#{root}/plugin.json")).fetch("version")
    abort "Invalid base version" unless release.match?(previous)
    if Gem::Version.new(plugin["version"]) <= Gem::Version.new(previous)
      abort "Plugin contents changed. Increase the version above #{previous}."
    end
  end
end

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
# The marketplace copies the plugin directory, without its source checkout.
%w[write edit technical-writing].each do |skill|
  dir = "#{root}/skills/#{skill}"
  body = File.read("#{dir}/SKILL.md")
  %w[argument language research].each do |topic|
    link = "../../editorial/#{topic}.md"
    target = File.join(dir, link)
    unless body.include?("](#{link})") && File.file?(target) && File.size?(target) &&
           File.realpath(target).start_with?(File.realpath(root) + "/")
      abort "Missing or nonportable #{topic} reference in #{skill}"
    end
  end
end
puts "#{name} #{plugin['version']}: #{skills.size} skill(s) validated"
