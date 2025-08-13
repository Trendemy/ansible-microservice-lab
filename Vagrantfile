Vagrant.configure("2") do |config|
	# WSL compatibility fixes
	config.vm.provider "virtualbox" do |vb|
		# Fix for WSL/VirtualBox compatibility
		vb.customize ["setextradata", :id, "VBoxInternal2/SharedFoldersEnableSymlinksCreate/vagrant", "1"]
		# Ensure headless mode works properly with WSL
		vb.gui = false
		# Fix the /dev/null issue with WSL
		vb.customize ["modifyvm", :id, "--uart1", "off"]
		vb.customize ["modifyvm", :id, "--uart2", "off"]
		vb.customize ["modifyvm", :id, "--uartmode1", "disconnected"]
		vb.customize ["modifyvm", :id, "--uartmode2", "disconnected"]
	end

	config.vm.define "node1" do |node1|
		node1.vm.box = "ubuntu/jammy64"
		node1.vm.hostname = "node1"
		node1.vm.network "private_network", ip: "192.168.56.10"
		# Disable the default shared folder to work with WSL
		node1.vm.synced_folder ".", "/vagrant", disabled: true
		node1.vm.provider "virtualbox" do |vb|
			vb.memory = "1024"
			vb.cpus = 1
		end
	end
	config.vm.define "node2" do |node2|
		node2.vm.box = "ubuntu/jammy64"
		node2.vm.hostname = "node2"
		node2.vm.network "private_network", ip: "192.168.56.20"
		# Disable the default shared folder to work with WSL
		node2.vm.synced_folder ".", "/vagrant", disabled: true
		node2.vm.provider "virtualbox" do |vb|
			vb.memory = "1024"
			vb.cpus = 1
		end
	end
	config.vm.define "node3" do |node3|
		node3.vm.box = "ubuntu/jammy64"
		node3.vm.hostname = "node3"
		node3.vm.network "private_network", ip: "192.168.56.30"
		# Disable the default shared folder to work with WSL
		node3.vm.synced_folder ".", "/vagrant", disabled: true
		node3.vm.provider "virtualbox" do |vb|
			vb.memory = "1024"
			vb.cpus = 1
		end
	end
	config.vm.define "node4" do |node4|
		node4.vm.box = "ubuntu/jammy64"
		node4.vm.hostname = "node4"
		node4.vm.network "private_network", ip: "192.168.56.40"
		# Disable the default shared folder to work with WSL
		node4.vm.synced_folder ".", "/vagrant", disabled: true
		node4.vm.provider "virtualbox" do |vb|
			vb.memory = "1024"
			vb.cpus = 1
		end
	end
end
